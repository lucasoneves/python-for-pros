def slugify(str):
  cleaned = str.strip().lower()
  return cleaned.replace(" ", "-")

print(slugify("Payments API with Python"))

def add_tag(name, tags=None):
  if tags is None:
    tags = []
  tags.append(name)
  return tags

add_tag("foo")  
print(add_tag("bar"))