FROM python:3.14-slim

# create user
RUN adduser --disabled-password --gecos '' appuser
RUN mkdir /app && chown -R appuser:appuser /app

# change user and workdir
USER appuser
WORKDIR /app

# copy local resources to image
COPY requirements.txt requirements.txt
COPY src/job/main.py main.py
COPY src/job/lib/ lib/

# install python libraries
RUN pip install --no-cache-dir --no-warn-script-location -r requirements.txt

# endpoint
ENTRYPOINT ["python", "main.py"]
CMD []
