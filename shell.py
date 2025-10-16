from productos.models import Producto

Producto.objects.create(
    nombre = "Desodorante",
    descripcion = "Olor chocolate",
    precio = 1000,
    stock = 10
)

Producto.objects.create(
    nombre = "Shampoo de Perrito",
    descripcion = "Shampoo para perritos con matico",
    precio = 3000,
    stock = 5
)

producto1 = Producto.objects.get(id=1)
print(producto1, producto1.descripcion, producto1.precio, producto1.stock)

producto1.precio = 3250

producto1.save()

producto1.delete()