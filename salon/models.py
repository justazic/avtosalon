from django.db import models

# Create your models here.

class Avtomobil(models.Model):
    nomi = models.CharField(max_length=100)
    modeli = models.CharField(max_length=50)
    ishlab_chiqarilgan_yil = models.IntegerField()
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    holati = models.CharField(
        max_length=20,
        choices=[
            ('yangi', 'Yangi'),
            ('xaydalgan', 'Xaydalgan'),
        ]
    )

    def __str__(self):
        return f"{self.ishlab_chiqarilgan_yil} {self.nomi} ({self.modeli})"

class Xodim(models.Model):
    ism = models.CharField(max_length=50)
    familiya = models.CharField(max_length=50)
    lavozim = models.CharField(max_length=50)
    telefon = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.ism} {self.familiya} - {self.lavozim}"

class Savdo(models.Model):
    avtomobil = models.ForeignKey(Avtomobil, on_delete=models.CASCADE)
    xodim = models.ForeignKey(Xodim, on_delete=models.SET_NULL, null=True)
    sana = models.DateField(auto_now_add=True)
    yakuniy_narx = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Savdo: {self.avtomobil.nomi} - {self.sana}"