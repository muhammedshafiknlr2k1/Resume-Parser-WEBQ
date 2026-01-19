from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Resume
from .parser.pdf_parser import parse_pdf
from .parser.word_parser import parse_word
from .parser.extractor import extract_data


class ResumeUploadAPI(APIView):
    def post(self, request):
        file = request.FILES.get('resume')

        if not file:
            return Response({'error': 'No file uploaded'}, status=400)

        ext = file.name.split('.')[-1].lower()

        if ext not in ['pdf', 'docx', 'doc']:
            return Response({'error': 'Unsupported file format'}, status=400)

        resume = Resume.objects.create(file=file)
        file_path = resume.file.path

        if ext == 'pdf':
            text = parse_pdf(file_path)
        else:
            text = parse_word(file_path)

        if not text.strip():
            return Response({'error': 'Could not extract text'}, status=400)

        data = extract_data(text)
        return Response(data)


def upload_page(request):
    return render(request, 'upload.html')

from .models import Employee, Education, Experience
class EmployeeCreateAPI(APIView):

    def post(self, request):
        data = request.data

        employee = Employee.objects.create(
            name=data.get("name"),
            email=data.get("email"),
            phone=data.get("phone"),
            skills=", ".join(data.get("skills", []))
        )

        for edu in data.get("education", []):
            Education.objects.create(
                employee=employee,
                degree=edu.get("degree"),
                college=edu.get("college"),
                batch=edu.get("batch"),
                cgpa=edu.get("cgpa"),
            )

        for exp in data.get("experience", []):
            Experience.objects.create(
                employee=employee,
                company=exp.get("company"),
                role=exp.get("role"),
                start_date=exp.get("start_date"),
                end_date=exp.get("end_date"),
            )

        return Response(
            {"message": "Employee saved successfully"},
            status=status.HTTP_201_CREATED
        )
