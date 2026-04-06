from django.db import models

class BtwBerekening(models.Model):
    bedrag_excl = models.FloatField()
    btw_percentage = models.FloatField()
    btw_bedrag = models.FloatField()
    totaal_incl = models.FloatField()
    datum = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"€{self.bedrag_excl} met {self.btw_percentage}% BTW"