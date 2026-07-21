# views.py

from django.shortcuts import render
from catalog.mock.tracks import tracks_data


def library(request):

    return render(
        request,
        "catalog/home.html",
        {
            "tracks": tracks_data,
            "recently_played": tracks_data[-3:],
        },
    )
