import json, yaml
json.dump(yaml.safe_load(open("policy.yml")), open("policy.json", "w"))

# yq -o json policy.yml > policy.json