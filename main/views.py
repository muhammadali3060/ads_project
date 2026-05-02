from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpRequest,HttpResponse
from django.core.paginator import Paginator

from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Category, Ads, Comment,AdsMark
from .forms import AdsForm,CommentForm


def all_ads(request:HttpRequest):
    categories=Category.objects.all()
    if request.user.is_authenticated:
        if request.GET.get('ads'):
            ads=[]
            adsmarks=AdsMark.objects.filter(user=request.user)
            for adsmark in adsmarks:
                ad=adsmark.ads
                ad.like=True
                ads.append(ad)
        else:
            ads=Ads.objects.all()
            for ad in ads:
                res=ad.adsmark.filter(user=request.user).exists()
                if res:
                    ad.like=True
    else:
        ads = Ads.objects.all()

    paginator=Paginator(ads,3)
    page=paginator.page(request.GET.get('page',1))

    context={
        'categories':categories,
        'page':page
    }

    return render(request,'main/index.html',context)


def ads_detail(request,pk:int):
    ad=get_object_or_404(Ads,id=pk)
    comments=Comment.objects.filter(ads=ad).order_by('-created')

    context={
        'ad': ad,
         'comment': comments,
         'form': CommentForm(),
         'comments':comments

    }
    return render(request,'main/detail.html',context)


def ads_by_category(request,category_id):
    categories=Category.objects.all()
    ads=Ads.objects.filter(category_id=category_id)

    context = {
        'categories': categories,
        'ads': ads,
        'form':CommentForm()
    }

    return render(request,'main/index.html',context)


def ads_create(request):
    if request.user.is_staff:
        if request.method=='POST':
            form=AdsForm(data=request.POST,files=request.FILES)
            if form.is_valid():
                ads=form.save()
                messages.success(request,'reklama mufavvaqiyatli qoshildi')
                return redirect('ads_detail',ads.id)
        form=AdsForm()
        context = {
            'form':form
        }
        return render(request,'main/add_ads.html',context)
    else:
        return redirect('ads')



def ads_update(request,pk):
    if request.user.is_staff:
        ad=Ads.objects.get(pk=pk)
        if request.method=='POST':
            form=AdsForm(data=request.POST,files=request.FILES,instance=ad)
            if form.is_valid():
                form.save()
                return redirect('ads')
        form=AdsForm(instance=ad)
        context = {
            'form':form
        }
        return render(request,'main/ads_update.html',context)
    else:
        return redirect('ads')


def ads_delete(request,pk:int):
    if request.user.is_staff:
        ad=Ads.objects.get(pk=pk)
        if request.method=='POST':
            ad.delete()
            messages.success(request,'reklama muvaffaqiyatli ochirildi')
            return redirect('ads')
        context={
            'ad':ad
        }
        messages.error(request,"shu reklama aniq ochirasizmi")
        return render(request,'main/confirm_delete.html',context)
    else:
        return redirect('ads')


# --------------------startcomment

def created_comment(request:HttpRequest,ads_id:int):
    if request.user.is_authenticated:
        if request.method=='POST':
            form=CommentForm(data=request.POST)
            if form.is_valid():
                ad=Ads.objects.get(pk=ads_id)
                comment=form.save(commit=False)
                comment.ads=ad
                comment.user=request.user
                comment.save()
        return redirect('ads_detail',ads_id)
    else:
        return redirect('ads')

@login_required(login_url='ads')
def update_comment(request,comment_id:int):
    comment=Comment.objects.get(pk=comment_id)
    if comment.user==request.user:
        if request.method=='POST':
            form=CommentForm(data=request.POST,instance=comment)
            if form.is_valid():
                comment=form.save(commit=False)
                comment.edited=True
                comment.save()
                return redirect('ads_detail',pk_id=comment.ads.id)
        else:
            form=CommentForm(instance=comment)
        context={
            'form':form
        }
        return render(request,'main/update_comment.html',context)
    else:
        return redirect('ads_detail', pk_id=comment.ads.id)

@login_required(login_url='ads')
def delete_comment(request,comment_id:int,ads_id:int):
    comment=get_object_or_404(Comment,id=comment_id)
    if comment.user == request.user or request.user.is_superuser:
        comment.delete()
    return redirect('ads_detail', pk_id=ads_id)

# --------------------endcomment


# --------------------start adsmark
@login_required(login_url='ads')
def add_adsmark(request:HttpRequest,ads_id:int):
    ads=get_object_or_404(Ads,pk=ads_id)
    adsmark, created=AdsMark.objects.get_or_create(ads=ads,user=request.user)
    if not created:
        adsmark.delete()
    current_page=request.META.get('HTTP_REFERER','ads')
    return redirect(current_page)


# --------------------end adsmark