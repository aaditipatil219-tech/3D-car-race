from django.shortcuts import render

def racing_game(request):
    return render(request, 'game.html')