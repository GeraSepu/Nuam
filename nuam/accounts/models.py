# usuarios/models.py (o en la app que uses)
from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    aprobado = models.BooleanField(default=False)

    def __str__(self):
        return f"Perfil de {self.user.username}"

# Crear o actualizar perfil automáticamente al crear usuario
@receiver(post_save, sender=User )
def crear_o_actualizar_perfil(sender, instance, created, **kwargs):
    if created:
        Perfil.objects.create(user=instance)
    instance.perfil.save()
