from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact
from .forms import ContactForm

def list_contacts(request):
    q = request.GET.get("q", "")
    contacts = Contact.objects.all()
    if q:
        contacts = contacts.filter(name__icontains=q)
    return render(request, "contacts/list.html", {"contacts": contacts, "q": q})

def create_contact(request):
    form = ContactForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("contacts:list")
    return render(request, "contacts/form.html", {"form": form, "title": "New Contact"})

def update_contact(request, pk):
    c = get_object_or_404(Contact, pk=pk)
    form = ContactForm(request.POST or None, instance=c)
    if form.is_valid():
        form.save()
        return redirect("contacts:list")
    return render(request, "contacts/form.html", {"form": form, "title": f"Edit {c.name}"})

def delete_contact(request, pk):
    c = get_object_or_404(Contact, pk=pk)
    if request.method == "POST":
        c.delete()
        return redirect("contacts:list")
    return render(request, "contacts/confirm_delete.html", {"contact": c})
