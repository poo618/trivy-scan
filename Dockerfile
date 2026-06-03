FROM python:3.9
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
USER root
ENV SECRET_KEY=mysecert
ADD . /tmp
EXPOSE 5000 
CMD ["python", "app.py"]