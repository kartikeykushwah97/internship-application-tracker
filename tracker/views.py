from django.shortcuts import (
                        render, 
                        redirect, 
                        get_object_or_404
                        )
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from tracker.models import Application, STATUS_CHOICES, PRIORITY_CHOICES
from .forms import ApplicationForm
from django.utils import timezone

def home(request):
    
    return render(request, 'tracker/home.html')

@login_required
def application_list(request):
    
    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()
    priority = request.GET.get("priority", "").strip()
 
    
    applications = Application.objects.filter(
        user = request.user
    )
    
    if query:
        applications = applications.filter(
            
            Q(company_name__icontains=query)|
            Q(role__icontains=query)
        )
        
    if status:
        applications = applications.filter(
            status=status
        )
        
    if priority:
        applications = applications.filter(
            priority=priority
        )
        
    context = {
            
        "applications": applications,
        "query": query,
        "status": status,
        "priority": priority,
        "status_choices": STATUS_CHOICES,
        "priority_choices": PRIORITY_CHOICES,
            
        }
    return render(request, 'tracker/application_list.html', context)

@login_required
def add_application(request):

    if request.method == "POST":

        form = ApplicationForm(request.POST, request.FILES)

        if form.is_valid():
            print("Form is valid")

            application = form.save(commit=False)

            application.user = request.user

            application.save()
            
            print("Appliation saved!")

            return redirect("application_list")
        else:
            print(form.errors)

    else:

        form = ApplicationForm()

    return render(request, "tracker/add_application.html", {"form": form},)

@login_required    
def application_detail(request, id):
    application = get_object_or_404(
        Application,
        id=id,
        user=request.user,
    )

    context = {
        "application": application,
    }

    return render(
        request,
        "tracker/application_detail.html",
        context,
    )
    
@login_required
def edit_application(request, id):
    
    application = get_object_or_404(
        Application,
        id=id,
        user=request.user,
    )
    
    if request.method == "POST":
        
        form = ApplicationForm(
            request.POST,
            request.FILES,
            instance=application,
        )
        
        if form.is_valid():
            form.save()
            return redirect("application_detail", id=application.id)
    
    else:
        form = ApplicationForm(instance=application)
        
    context = {
        "form": form,
        "application": application,
    }
    
    return render(
        request, 
        "tracker/edit_application.html",
        context,
    )
    
    
@login_required
def delete_application(request, id):
    
    application = get_object_or_404(
        Application,
        id=id,
        user=request.user,
    )
    
    if request.method == "POST":
        application.delete()
        return redirect("application_list")
    
    context = {
        "application": application,
    }
    
    return render(
        request,
        "tracker/delete_application.html",
        context,
    )
    
    
@login_required
def dashboard(request):

    applications = Application.objects.filter(
        user=request.user
    )
    
    upcoming_deadlines = applications.filter(deadline__isnull=False).exclude(status__in=["REJECTED", "ACCEPTED", "DECLINED"]).order_by("deadline")[:5]
    
    now = timezone.now()

    upcoming_interviews = applications.filter(
        interview_date__gte=now
    ).order_by("interview_date")[:5]
    
    priority_applications = applications.filter(
        priority="HIGH"
    ).order_by("-created_at")[:5]
    
    total = applications.count()
    applied = applications.filter(status="APPLIED").count()
    online_assessment = applications.filter(status="ONLINE ASSESSMENT").count()
    interview = applications.filter(status="INTERVIEW").count()
    offer = applications.filter(status="OFFER").count()
    rejected = applications.filter(status="REJECTED").count()
    declined = applications.filter(status="DECLINED").count()
    accepted = applications.filter(status="ACCEPTED").count()
    recent_applications = applications.order_by("-created_at")[:5]
    
    interview_rate = round((interview / total * 100), 1) if total else 0
    offer_rate = round((offer / interview * 100), 1) if interview else 0
    acceptance_rate = round((accepted / offer * 100), 1) if offer else 0
    
    
    context = {

        "total": total,

        "applied": applied,

        "online_assessment": online_assessment,

        "interview": interview,

        "offer": offer,

        "rejected": rejected,

        "accepted": accepted,

        "declined": declined,

        "interview_rate": interview_rate,

        "offer_rate": offer_rate,

        "acceptance_rate": acceptance_rate,
        
        "recent_applications": recent_applications,
        
        "upcoming_deadlines": upcoming_deadlines,
        
        "upcoming_interviews": upcoming_interviews,
        
        "priority_applications": priority_applications,
    }

    return render(
        request,
        "tracker/dashboard.html",
        context,
    )