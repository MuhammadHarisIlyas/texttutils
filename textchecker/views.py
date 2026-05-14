# this file is created by me

from django.http import HttpResponse
from django.shortcuts import render

# -----------------------------------------

def index(request):
    return render(request, 'index2.html')


def about(request):
    return render(request, 'about.html')


def services(request):
    return render(request, 'services.html')


def contact(request):
    return render(request, 'contacts.html')


def analyze(request):

    # Get the text
    djtext = request.POST.get('text', 'default')

    # Check checkbox values
    removpunc = request.POST.get('removpunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    extraspaceremover = request.POST.get('extraspaceremover', 'off')

    analyzed = ""
    purpose = []

    # Check if at least one checkbox is selected
    if (
        removpunc != "on"
        and fullcaps != "on"
        and newlineremover != "on"
        and extraspaceremover != "on"
    ):
        return HttpResponse("Error: Please select any operation")

    # 1. Remove punctuation
    if removpunc == 'on':

        punctuations = '''!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~'''

        analyzed = ""

        for char in djtext:
            if char not in punctuations:
                analyzed += char

        djtext = analyzed
        purpose.append("Removed Punctuations")

    # 2. Convert to uppercase
    if fullcaps == 'on':

        analyzed = ""

        for char in djtext:
            analyzed += char.upper()

        djtext = analyzed
        purpose.append("Converted to Uppercase")

    # 3. Remove new lines
    if newlineremover == 'on':

        analyzed = ""

        for char in djtext:
            if char != '\n' and char != '\r':
                analyzed += char

        djtext = analyzed
        purpose.append("Removed New Lines")

    # 4. Remove extra spaces
    if extraspaceremover == 'on':

        analyzed = ""

        for index, char in enumerate(djtext):

            if index == len(djtext) - 1:
                analyzed += char

            elif not (djtext[index] == " " and djtext[index + 1] == " "):
                analyzed += char

        djtext = analyzed
        purpose.append("Removed Extra Spaces")

    params = {
        'purpose': ", ".join(purpose),
        'analyzed_text': djtext
    }

    return render(request, 'analyze.html', params)