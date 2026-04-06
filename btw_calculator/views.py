from django.shortcuts import render
from .models import BtwBerekening

def btw_berekening(request):
    result = None
    history = BtwBerekening.objects.all().order_by('-datum')[:5]

    if request.method == 'POST':
        bedrag_excl = float(request.POST.get('bedrag_excl'))
        btw_percentage = float(request.POST.get('btw_percentage'))

        # Formule
        btw_bedrag = bedrag_excl * (btw_percentage / 100)
        totaal_incl = bedrag_excl + btw_bedrag

        # Opslaan in database
        BtwBerekening.objects.create(
            bedrag_excl=bedrag_excl,
            btw_percentage=btw_percentage,
            btw_bedrag=btw_bedrag,
            totaal_incl=totaal_incl
        )

        result = {
            'btw_bedrag': round(btw_bedrag, 2),
            'totaal_incl': round(totaal_incl, 2)
        }

        history = BtwBerekening.objects.all().order_by('-datum')[:5]

    return render(request, 'btw.html', {'result': result, 'history': history})