from django.shortcuts import render
from landingpageapp.utils import get_phone_data_from_api
from django.views import View

# Create your views here.

def index(request):
    result1,result2,result3 = get_phone_data_from_api()
    print(result1,result2,result3)


    name = "funbi"
    context = {"name": name,"phone_name":result1,"phone_price": result3}
    return render(request,"indexx.html",context)

class PhoneDataView(View):
    def get(self,request): #get method
        result1,result2 = get_phone_data_from_api()
        context = {
            "phone_name": result1,
            "phone_color": result2,
            
        }
        return render(request,'indexx.html',context)

