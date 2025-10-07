from django.shortcuts import render
from .forms import ImageUploadForm
from .ocr_utils import extract_text_from_image  # 👈 Now this works

def image_upload_view(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.cleaned_data['image']
            extracted_text = extract_text_from_image(image)
            return render(request, 'imagetotext/result.html', {'extracted_text': extracted_text})
    else:
        form = ImageUploadForm()
    return render(request, 'imagetotext/upload.html', {'form': form})

def result_view(request):
    return render(request, 'imagetotext/result.html')
