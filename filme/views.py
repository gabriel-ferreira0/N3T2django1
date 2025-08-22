# filme/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Filme
from .forms import FilmeForm

def filmes_lista(request):
    filmes = Filme.objects.all()
    return render(request, 'filme/filme_lista.html', {'filmes': filmes})

def filmes_detalhes(request, pk):
    filme = get_object_or_404(Filme, pk=pk)
    return render(request, 'filme/filmes_detalhes.html', {'filme': filme})

def filmes_criar(request):
    if request.method == 'POST':
        form = FilmeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('filmes_lista')
    else:
        form = FilmeForm()
    return render(request, 'filme/filmes_form.html', {'form': form})

def filmes_editar(request, pk):
    filme = get_object_or_404(Filme, pk=pk)
    if request.method == 'POST':
        form = FilmeForm(request.POST, instance=filme)
        if form.is_valid():
            form.save()
            return redirect('filmes_detalhes', pk=filme.pk)
    else:
        form = FilmeForm(instance=filme)
    return render(request, 'filme/filmes_form.html', {'form': form})

def filmes_excluir(request, pk):
    filme = get_object_or_404(Filme, pk=pk)
    if request.method == 'POST':
        filme.delete()
        return redirect('filmes_lista')
    return render(request, 'filme/filmes_confirmar_exclusao.html', {'filme': filme})
