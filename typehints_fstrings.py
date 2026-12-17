def build_project(name, **kwargs):
  project = { "name": name, "slug": slugify(name)}
  project.update(kwargs)
  return project
  
def slugify(txt: str) -> str:
  return txt.replace(" ", "-").lower()

print(slugify("Payments Api Project"))
print(build_project("Build an Api with FastAPI", description="Learn how to build an API with FastApi", active=True))  # noqa: E501
