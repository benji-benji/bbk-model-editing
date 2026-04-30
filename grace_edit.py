import torch
import torch.nn as nn
import transformers


# ::::::: UTILS ::::::::::::::

def euclidean_distance(query, key):
    # Euclidean distance
    if len(key.shape) < 2:
        key = key.view(1, -1)
    return torch.cdist(key, query, p=2)

def brackets_to_periods(name: str) -> str:
    return name.replace("[", ".").replace("]", "")

def parent_module(model, pname: str):
    components = pname.split('.')
    parent = model
    for component in components[:-1]:
        if hasattr(parent, component):
            parent = getattr(parent, component)
        elif component.isdigit():
            parent = parent[int(component)]
        else:
            raise RuntimeError(f"Couldn't find child module {component}")
    if not hasattr(parent, components[-1]):
        raise RuntimeError(f"Couldn't find child module {components[-1]}")
    return parent



# ::::: MAIN GRACE CLASS :::::::::

class GRACE(torch.nn.Module):
    def __init__(
        self, model, 
        layer, 
        init_epsilon, 
        learning_rate, 
        device, 
        generation=False
        ):
        super(GRACE, self).__init__()
        self.log_dict = {}
        self.generation = generation
        self.learning_rate = learning_rate
        self.model = model
        
        suffixes = [".weight", ".bias"]
        self.layer = layer.rsplit(".", 1)[0] if any(layer.endswith(x) for x in suffixes) else layer
        
        for n, p in self.model.named_parameters():
            p.requires_grad = False

        
        if isinstance(self.model, transformers.models.gpt2.modeling_gpt2.GPT2LMHeadModel):
            transpose = False 
        else:
            transpose = True
            
        # --- Add GRACE to chosen layers ---
        edit_module = parent_module(self.model, brackets_to_periods(self.layer))
        layer_name = self.layer.rsplit(".", 1)[-1]
        original_layer = getattr(edit_module, layer_name)
        setattr(edit_module, layer_name, GRACEAdaptor(original_layer, init_epsilon, device, transpose).to(device))

    def _get_adapter(self):
        edit_module = parent_module(self.model, brackets_to_periods(self.layer))
        layer_name = self.layer.rsplit(".", 1)[-1]
        return getattr(edit_module, layer_name)

    
    def edit(self, tokens):
        adapter = self._get_adapter()
        adapter.training = True
        adapter.edit_label = tokens["labels"]

        for i in range(200):
            adapter.iter = i
            outputs = self.model(**tokens)
            if i == 0:
                optimizer = torch.optim.Adam(self.model.parameters(), self.learning_rate)
            loss = outputs.loss
            loss.backward()
            optimizer.step()
            optimizer.zero_grad()

        adapter.training = False
        self.chosen_key = adapter.chosen_key
        self.nkeys = len(adapter.keys)
        self.epsilons = len(adapter.epsilons)


# :::::::  ADAPTOR ::::::: 

class GRACEAdaptor(torch.nn.Module):
    def __init__(
        self,
        layer: nn.Module,
        init_epsilon: float,
        device: str,
        transpose: bool = True,
    ):
        super(GRACEAdaptor, self).__init__()
        self.layer = layer
        self.init_epsilon = init_epsilon
        self.device = device
        self.key_id = -1       # which token position to use as query (default: last)
        self.training = False  # controls codebook modification vs pure retrieval
        
     # Linear: weight = [d_out, d_in]
        if transpose == True:
            self.key_shape = layer.weight.shape[1]
            self.value_shape = layer.weight.shape[0]
        else:
            self.key_shape = layer.weight.shape[0]
            self.value_shape = layer.weight.shape[1]
    
    def add_key(self, new_key, new_value):
        keys = torch.vstack([self.keys, new_key.detach()]) # Add new key to list of keys

        values = torch.nn.Parameter(torch.vstack([self.values, new_value]), requires_grad=True) # Add new value to list of values

        new_epsilon = torch.tensor(self.init_epsilon, device=self.device).view(1)
        epsilons = torch.vstack([self.epsilons, new_epsilon]) # Add new epsilon to list of epsilons

        key_labels = self.key_labels + [self.edit_label] # Add new key_label to list of key_labels

        return keys, values, epsilons, key_labels
    
    def init_key_value(self, query, value):
        key = query.detach()
        value = value
        epsilon = torch.tensor(self.init_epsilon, device=self.device, requires_grad=False).view(1)
        key_label = [self.edit_label]
        return key, value, epsilon, key_label
            
    def label_match(self, edit_label, key_label):
        return edit_label.float().mean() == key_label.float().mean()

    def split_epsilons_in_half(self, nearest_key, smallest_distance):
        self.epsilons[nearest_key] = (smallest_distance / 2) - 1e-5 # Cut nearest epsilon in half
        self.epsilons[-1] = smallest_distance / 2 # Cut new epsilon in half
            
            
    def forward(self, *args):
        # Run layer forward and save what it would have returned for this instance
        layer_out = self.layer(*args)

        ### If training, we need to modify the codebook
        if (not self.training) & ('keys' not in self.__dict__):
            # If it's not training time and we haven't added any keys yet (this is before doing any editing)
            return layer_out
        else:
                token_to_edit = min(self.key_id, args[0].shape[1]-1)
                query = args[0][:, token_to_edit, :] # Just use activation for last token
                new_value = torch.nn.Parameter(torch.rand(1, self.value_shape, requires_grad=True, device=self.device))

                if 'keys' not in self.__dict__:
                    # If no keys exist, initialize keys, values, epsilons, and key labels
                    self.keys, self.values, self.epsilons, self.key_labels = self.init_key_value(query, new_value)
                elif self.iter == 0:
                    # Keys exist, so we have decide whether or not to update them (the fact that we've made it to this point means there was an error!)

                    # --- search through keys for a match for query ---
                    dists = torch.stack([euclidean_distance(query, key).view(-1, 1) for key in self.keys]).view(-1, len(query))

                    smallest_distance, nearest_key = dists.min(0)

                    if smallest_distance > (self.init_epsilon + self.epsilons[nearest_key]):
                        # If there's no close key, make a new key                    
                        self.keys, self.values, self.epsilons, self.key_labels = self.add_key(query, new_value)
                    else:
                        # If there is a close key, we need to handle conflicts
                        if not self.label_match(self.edit_label, self.key_labels[nearest_key]):
                            self.keys, self.values, self.epsilons, self.key_labels = self.add_key(query, new_value)
                            self.split_epsilons_in_half(nearest_key, smallest_distance)
                        else:
                            # If the current label is the SAME as the nearest label, just make the nearest epsilon bigger
                            if smallest_distance > self.epsilons[nearest_key]:
                                    self.epsilons[nearest_key] = smallest_distance # Replace nearest epsilon with dist between old key and new key
                else:
                    # If not iter 0, we don't need to change keys, we just need to learn the value
                    pass

        # --- check if any batch elements require value retrieval ---
        dists = torch.stack([euclidean_distance(query, key).view(-1, 1) for key in self.keys]).view(-1, len(query))
        smallest_dist, self.chosen_key = dists.min(0)
        smallest_dist = smallest_dist.view(-1, 1)
        chosen_value = self.values[self.chosen_key]
        eps = self.epsilons[self.chosen_key].view(-1, 1)

        # --- replace prompt tokens with retrieved values ---
        layer_out[:, :token_to_edit] = torch.where((smallest_dist <= eps), chosen_value, layer_out[:, :token_to_edit])
        return layer_out
                
