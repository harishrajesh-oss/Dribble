from django.shortcuts import render

def home(request):
    shots = [
        {"image": "https://picsum.photos/seed/1/400/300", "designer": "Aarav Shah", "likes": 245},
        {"image": "https://picsum.photos/seed/2/400/300", "designer": "Mia Chen", "likes": 312},
        {"image": "https://picsum.photos/seed/3/400/300", "designer": "Leo Garcia", "likes": 189},
        {"image": "https://picsum.photos/seed/4/400/300", "designer": "Sara Khan", "likes": 421},
        {"image": "https://picsum.photos/seed/5/400/300", "designer": "Tom Baker", "likes": 98},
        {"image": "https://picsum.photos/seed/6/400/300", "designer": "Nina Rao", "likes": 276},
    ]
    return render(request, "home.html", {"shots": shots})