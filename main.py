from datetime import date

project_name = "Payments Api"
slug = "payments-api"

print(slug)

for item in slug:
    print(item)
    
print("a","b","c")

full_name = "Lucas de Oliveira Neves"
is_active = False
print(f"Olá, {full_name}!")

if is_active:
    print("Parabéns! Seu cadastro está ativo")
else:
    print("Corrija seu cadastro! Está inativo no momento!")
    
price = 12
total_amount = 2 * price

print(total_amount)

points = 23

if points <= 20:
    print("Pontuou menos!")
    
print(date.today())

total_price = 20

print(f"R${total_price}")