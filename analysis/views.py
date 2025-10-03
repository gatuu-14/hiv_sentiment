from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import SentimentRecord, DatasetEntry, Feedback
from django.utils import timezone
import matplotlib.pyplot as plt
import io
import urllib, base64

def home(request):
    return render(request, "home.html")


def dataset(request):
    entries = DatasetEntry.objects.all()
    return render(request, "dataset.html", {"entries": entries})


def records(request):
    data = SentimentRecord.objects.all().order_by("-created_at")
    return render(request, "records.html", {"records": data})


def about(request):
    return render(request, "about.html")


def feedback(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        Feedback.objects.create(name=name, email=email, message=message, submitted_at=timezone.now())
        return redirect("feedback")  # reload page after submit

    feedbacks = Feedback.objects.all().order_by("-submitted_at")
    return render(request, "feedback.html", {"feedbacks": feedbacks})

def charts(request):
    # Get data from DB
    records = SentimentRecord.objects.all()
    sentiments = [r.prediction for r in records]

    # Count occurrences
    sentiment_counts = {"positive": 0, "negative": 0, "neutral": 0}
    for s in sentiments:
        if s in sentiment_counts:
            sentiment_counts[s] += 1

    # Plot
    plt.figure(figsize=(5,4))
    plt.bar(sentiment_counts.keys(), sentiment_counts.values(),
            color=["green","red","blue"])
    plt.title("Sentiment Distribution on HIV/AIDS in Kenya")
    plt.xlabel("Sentiment")
    plt.ylabel("Count")

    # Save to buffer
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    string = base64.b64encode(buf.read())
    uri = urllib.parse.quote(string)
    buf.close()

    return render(request, "charts.html", {"data": uri})


