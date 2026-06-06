from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from guestbook.models import Guestbook
from guestbook.forms import GuestbookForm

def guestbook_list(request):
    guestbooks = Guestbook.objects.filter(status='active').order_by('-created_at')
    context = {'guestbooks': guestbooks}
    return render(request, "index.html", context)

def guestbook_create(request):
    form = GuestbookForm()
    if request.method == 'GET':
        return render(request, 'guestbook_create.html', {'form': form})
    elif request.method == 'POST':
        form = GuestbookForm(request.POST)
        if form.is_valid():
            guestbook = Guestbook(
                autor_name=request.POST.get("autor_name"),
                autor_email=request.POST.get("autor_email"),
                text=request.POST.get("text"),
            )
            guestbook.save()
            return redirect("guestbook")
        return render(request, 'guestbook_create.html', {'form': form})

def guestbook_update(request, pk):
    guestbook = get_object_or_404(Guestbook, pk=pk)
    form = GuestbookForm(initial={
        'autor_name': guestbook.autor_name,
        'autor_email': guestbook.autor_email,
        'text': guestbook.text,
        'status': guestbook.status,
    })
    context = {'form': form}

    if request.method == 'GET':
        context['action'] = reverse('guestbook_update', kwargs={'pk': guestbook.pk})
        return render(request, 'guestbook_update.html', context)
    elif request.method == 'POST':
        form = GuestbookForm(request.POST, instance=guestbook)
        if form.is_valid():
            guestbook.autor_name = request.POST.get("autor_name")
            guestbook.autor_email = request.POST.get("autor_email")
            guestbook.text = request.POST.get("text")
            guestbook.status = request.POST.get("status")
            guestbook.save()
            return redirect('guestbook')
        return render(request, 'guestbook_update.html', {'form': form})


def guestbook_delete(request, pk):
    guestbook = get_object_or_404(Guestbook, pk=pk)
    if request.method == 'POST':
        email = request.POST.get('email')
        if email == guestbook.autor_email:
            guestbook.delete()
            return redirect('guestbook')
        else:
            guestbooks = Guestbook.objects.filter(status='active').order_by('-created_at')
            return render(request, 'index.html', {
                'guestbooks': guestbooks,
                'error': 'Email не совпадает!',
                'error_pk': pk
            })
    return redirect('guestbook')
