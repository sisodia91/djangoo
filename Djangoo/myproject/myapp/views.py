from django.shortcuts import render, redirect, get_object_or_404
from .models import Member
from .forms import MemberForm


def home(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MemberForm()
    members = Member.objects.all()
    return render(request, 'myapp/home.html', {'form': form, 'members': members})


def update_member(request, id):
    members = Member.objects.all()
    member = get_object_or_404(members, id=id)

    if request.method == 'POST':
        member.name = request.POST['name']
        member.email = request.POST['email']
        member.contact = request.POST['contact']
        member.save()
        return redirect('home')

    return render(request, 'myapp/update.html', {'member': member})

def delete_member(request, id):
    members = Member.objects.all()
    member = get_object_or_404(members, id=id)

    if request.method == 'POST':
        member.delete()
        return redirect('home')

    return render(request, 'myapp/delete.html', {'member': member})