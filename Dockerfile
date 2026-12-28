# (c) vinaylabs.com | Vinay | Licensed to enrolled Udemy students for personal study only | Not for redistribution
# Section 3 target: multi-stage, pinned by digest, no build tools, non-root, tight COPY.
# Replace each <DIGEST> with the digest you recorded in step 3 of the lab.
FROM python:3.11-slim-bookworm@sha256:239247b4474bd06f64928957080b8b3f0e6b889288c1d1c9cbe77ad489628254 AS build
WORKDIR /src
COPY requirements.txt .
RUN pip install --no-cache-dir --target /deps -r requirements.txt

FROM gcr.io/distroless/python3-debian12:nonroot@sha256:7d1042ce588ab97019fe95c24ffca7bc5a82ccdac572511d5e09bda4435c89c5
WORKDIR /app
COPY --from=build /deps /deps
COPY app.py .
ENV PYTHONPATH=/deps
USER nonroot
EXPOSE 8080
CMD ["app.py"]
