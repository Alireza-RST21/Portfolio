from django.shortcuts import render
from works_app.models import Work
from contact_app.models import Contact,Form
from skills_app.models import Skill

def index(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        sub=request.POST.get('sub')
        body=request.POST.get('body')
        Form.objects.create(name=name,email=email,sub=sub,body=body)

    works = Work.objects.all()
    contacts = Contact.objects.get(id=1)
    skills =Skill.objects.all()

    return render(request,'index.html',context={"works":works,"contacts":contacts,'skills':skills})