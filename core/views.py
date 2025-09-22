from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import GroupCreateForm
from django.db.models import Q

from .models import Category, Service, Subscription, Group, GroupMembership


def home(request):
    return render(request, 'core/home.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})


@login_required
def profile(request):
    user = request.user
    return render(request, 'core/profile.html', {'user': user})


def catalog(request):
    categories = Category.objects.all()
    return render(request, 'core/catalog.html', {'categories': categories})


def service_list(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    services = Service.objects.filter(category=category)
    return render(request, 'core/service_list.html', {
        'category': category,
        'services': services
    })


@login_required
def subscribe_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    already_subscribed = Subscription.objects.filter(user=request.user, service=service).exists()

    if already_subscribed:
        messages.info(request, 'Siz allaqachon bu servishga obuna bo‘lgansiz.')
    else:
        Subscription.objects.create(user=request.user, service=service)
        messages.success(request, f'{service.name} servisiga muvaffaqiyatli obuna bo‘ldingiz.')

    return redirect('service_list', category_id=service.category.id)


def group_list(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    groups = Group.objects.filter(service=service)
    memberships = GroupMembership.objects.filter(user=request.user) if request.user.is_authenticated else []
    joined_group_ids = [m.group.id for m in memberships]

    return render(request, 'group_list.html', {
        'service': service,
        'groups': groups,
        'joined_group_ids': joined_group_ids,
    })


@login_required
def join_group(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    current_members = GroupMembership.objects.filter(group=group).count()

    if GroupMembership.objects.filter(group=group, user=request.user).exists():
        messages.warning(request, "Siz bu guruhga allaqachon qo‘shilgansiz.")
        return redirect('group_list', service_id=group.service.id)

    if current_members >= group.max_members:
        messages.error(request, "Bu guruhda yetarli joy qolmagan.")
        return redirect('group_list', service_id=group.service.id)

    GroupMembership.objects.create(user=request.user, group=group)
    messages.success(request, f"'{group.name}' guruhiga muvaffaqiyatli qo‘shildingiz!")
    return redirect('profile')


@login_required
def create_group(request):
    if request.method == 'POST':
        form = GroupCreateForm(request.POST)
        if form.is_valid():
            group = form.save(commit=False)
            group.creator = request.user
            group.save()

            # ✅ Foydalanuvchini avtomatik ravishda guruhga qo‘shish
            GroupMembership.objects.create(user=request.user, group=group)

            messages.success(request, f"✅ '{group.name}' nomli guruh yaratildi va siz guruhga qo‘shildingiz.")
            return redirect('profile')
    else:
        form = GroupCreateForm()

    return render(request, 'core/create_group.html', {'form': form})

@login_required
def leave_group(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    membership = GroupMembership.objects.filter(user=request.user, group=group).first()
    if membership:
        membership.delete()
        messages.info(request, f"❌ '{group.name}' guruhidan chiqdingiz.")
    else:
        messages.warning(request, "⚠️ Siz bu guruh a'zosi emassiz.")
    return redirect('profile')


def search_view(request):
    query = request.GET.get('q')
    results = []
    if query:
        results = Service.objects.filter(name__icontains=query)
    return render(request, 'core/search_results.html', {'results': results, 'query': query})


@login_required
def delete_group(request, pk):
    group = get_object_or_404(Group, pk=pk)

    if group.creator != request.user:
        messages.error(request, "Faqat o'zingiz yaratgan guruhni o'chira olasiz.")
        return redirect('profile')

    group.delete()
    messages.success(request, "Guruh muvaffaqiyatli o‘chirildi.")
    return redirect('profile')


def search_view(request):
    query = request.GET.get('q', '')
    services = Service.objects.filter(name__icontains=query)
    groups = Group.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query) |
        Q(telegram_username__icontains=query) |
        Q(service__name__icontains=query)
    )

    return render(request, 'core/search_results.html', {
        'query': query,
        'services': services,
        'groups': groups,
    })