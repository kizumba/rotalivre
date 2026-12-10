from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.db.models import Sum
from .models import Deposito, DepositoColaborador


def _recalcular(deposito_id):
    total = DepositoColaborador.objects.filter(
        deposito_id=deposito_id
    ).aggregate(t=Sum("valor_pago"))["t"] or 0
    Deposito.objects.filter(pk=deposito_id).update(valor_total=total)


@receiver(post_save, sender=DepositoColaborador)
def atualizar_total_ao_salvar(sender, instance, **kwargs):
    _recalcular(instance.deposito_id)


@receiver(post_delete, sender=DepositoColaborador)
def atualizar_total_ao_deletar(sender, instance, **kwargs):
    _recalcular(instance.deposito_id)