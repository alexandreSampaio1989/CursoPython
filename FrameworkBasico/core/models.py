from django.db import models

class Person(models.Model):
    first_name = models.CharField('Primeiro Nome', max_length=100)
    last_name = models.CharField('Último nome', max_length=100)
    age = models.IntegerField('Idade')
    email = models.EmailField('E-Mail', max_length=100)
    phone = models.CharField('Telefone', max_length=12)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    class Meta:
        db_table = 'person'
        ordering = ['first_name', 'last_name']
        unique_together = (('first_name', 'last_name'),)
        verbose_name = "Pessoa"
        verbose_name_plural = "Pessoas"

class Product(models.Model):
    title = models.CharField('Nome', max_length=100)
    price = models.DecimalField('Preço', max_digits=7, decimal_places=2)
    stock = models.IntegerField('Quantidade')

    def __str__(self):
        return f'{self.title}'

    class Meta:
        db_table = 'product'
        ordering = ['title']
        unique_together = (('title', 'price'),)
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"

class Address(models.Model):
    street = models.CharField('Rua', max_length=100)
    city = models.CharField('Cidade', max_length=100)
    state = models.CharField('Estado', max_length=100)
    zip_code = models.CharField('CEP', max_length=10)
    def __str__(self):
        return f'{self.street} {self.city} {self.state} {self.zip_code}'

    class Meta:
        db_table = 'address'
        verbose_name = "Endereço"
        verbose_name_plural = "Endereços"

class Client(models.Model):
    person = models.OneToOneField(Person, on_delete=models.CASCADE)
    address = models.ForeignKey(Address, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.person.first_name} {self.person.last_name}'

    class Meta:
        db_table = 'client'
        unique_together = (('person', 'address'),)
        ordering = ['person', 'address']
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
