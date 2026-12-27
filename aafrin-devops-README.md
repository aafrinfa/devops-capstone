## Devops capstone project

## By Aafrin Fathima- 231401001
## PDA- Batch 4
## Date: 26.12.2026

## Inital configuration

*Created the repo<br>
*Initialized the git<br>
*Created the screenshots folder<br>

<img src="screenshots/devops_initialize.png" width="400">
<img src="screenshots/devops_initialize2.png" width="400">

## Q1 - Jira

Created scrum project<br>
<img src="screenshots/q1_1.png" width="400">
<br>
Created epic<br>
<img src="screenshots/q1_2.png" width="400">
<br>
Created 6 stories under the epic with the keys HD -2, HD -3, HD -4, HD -5, HD -6, HD -7<br>
<img src="screenshots/q1_3.png" width="400">
<br>
Created a sprint with the following items<br>
<img src="screenshots/q1_4.png" width="400">
<br>
Active board at the start<br>
<img src="screenshots/q1_5.png" width="400">
<br>
Active board at the end<br>
<img src="screenshots/q1_6.png" width="400">
<br>

## Q2 - Docker basics

### Completed in kodekloud

Docker version and system info<br>
Code: docker --version 
Code: docker info
<img src="screenshots/q2_1.png" width="400">
<br>
nginx container in the background, named web-test , on host port 8081<br>
<img src="screenshots/q2_2.png" width="400">
<br>
 List containers, view its logs, open a shell inside it and inspect its IP address<br>
<img src="screenshots/q2_3.png" width="400">
<br>
Stop, restart and remove the container.<br>
<img src="screenshots/q2_4.png" width="400">
<br>

# Q3 - Docker pull 

### Completed in kodekloud

Pull python:3.12-slim and nginx:alpine <br>
<img src="screenshots/q3_1.png" width="400">
<br>
Pull python:3.12 and compare its size with the slim image<br>
<img src="screenshots/q3_2.png" width="400">
<br>
Show the digest of one image and pull that image again by digest<br>
<img src="screenshots/q3_3.png" width="400">
<br>

# Q4 - Docker image

### Includes project folder with files

File creation <br>
<img src="screenshots/q4_1.png" width="400">
<br>
App creation<br>
<img src="screenshots/q4_2.png" width="400">
<br>
Dockerfile creation<br>
<img src="screenshots/q4_3.png" width="400">
<br>
Requirements creation<br>
<img src="screenshots/q4_4.png" width="400">
<br>
.dockerignore creation<br>
<img src="screenshots/q4_5.png" width="400">
<br>
Build the container<br>
docker build -t hello-app:v1 .<br>
<img src="screenshots/q4_6.png" width="400">
<br>
Run and use curl to test<br>
docker run -d --name hello-container -p 5000:5000 hello-app:v1<br>
curl http://localhost:5000<br>
<img src="screenshots/q4_7.png" width="400">
<br>
Change app.py file(include v2)<br>
<img src="screenshots/q4_8.png" width="400">
<br>
Build this image<br>
<img src="screenshots/q4_9.png" width="400">
<br>
Remove previous container<br>
Run new container<br>
Use curl to test<br>
<img src="screenshots/q4_10.png" width="400">
<br>
Run the history commands for both version and save it in a text file<br>
<img src="screenshots/q4_11.png" width="400">
<br>
Tag the image and check the list of images<br>
<img src="screenshots/q4_12.png" width="400">
<br>
Login to docker hub and push the imagw<br>
<img src="screenshots/q4_13.png" width="400">
<br>
Docker hub profile<br>
<img src="screenshots/q4_14.png" width="400">
<br>
https://hub.docker.com/r/aafrinfa/hello-app<br>



# Q5 - Docker volume

### Includes project folder with files

Question 5 initialization <br>
<img src="screenshots/q5_1.png" width="400">
<br>
Create and inspect volume<br>
<img src="screenshots/q5_2.png" width="400">
<br>
Run the container mounted on the named volume and run it 5 times, check the count<br>
<img src="screenshots/q5_3.png" width="400">
<br>
<img src="screenshots/q5_4.png" width="400">
<br>
Remove the previous container, create a new container mounted on the same volume and run it again 2 times, check the count<br>
<img src="screenshots/q5_5.png" width="400">
<br>
Run python:3.12-slim with a bind mount of your project folder and show that a file edited on the host is visible inside.<br>
<img src="screenshots/q5_6.png" width="400">
<br>
<img src="screenshots/q5_7.png" width="400">
<br>

# Q6 - Docker network

### Includes combined project folder with files for both Q6 and Q7

Initialization<br>
<img src="screenshots/q6_1.png" width="400">
<br>
Create custom Network, run 2 apps and call http://web1:5000 from inside it, using urllib<br>
<img src="screenshots/q6_2.png" width="400">
<br>
Run both containers on the default bridge network, repeat the call<br>
Explanation:<br>
The user-defined bridge network hello-net provides automatic DNS resolution between containers. Therefore, web2 can access web1 using its container name.
<br>
The default bridge network does not provide automatic container-name DNS resolution. Containers need IP addresses or legacy linking to communicate by name.
<br>
<img src="screenshots/q6_3.png" width="400">
<br>
Inspect the network and ip addresses<br>
<img src="screenshots/q6_4.png" width="400">
<br>

# Q7 - Docker compose

### Includes combined project folder with files for both Q6 and Q7

Create yaml and .env file<br>
<img src="screenshots/q7_1.png" width="400">
<br>

### Docker Compose Configuration

```yaml
services:
  web1:
    build: .
    container_name: web1
    ports:
      - "5000:5000"
    environment:
      GREETING: ${GREETING}
    volumes:
      - shared-data:/data
    networks:
      - hello-network
    healthcheck:
      test:
        - CMD
        - python
        - -c
        - "import urllib.request; urllib.request.urlopen('http://localhost:5000/')"
      interval: 10s
      timeout: 5s
      retries: 3
      start_period: 5s

  web2:
    build: .
    container_name: web2
    ports:
      - "5003:5000"
    environment:
      GREETING: ${GREETING}
    volumes:
      - shared-data:/data
    networks:
      - hello-network
    depends_on:
      web1:
        condition: service_healthy

volumes:
  shared-data:

networks:
  hello-network:
    driver: bridge
```
<br>
Build the compose<br>
<img src="screenshots/q7_2.png" width="400">
<br>
Check the docker compose ps output and both services output
<br>
<img src="screenshots/q7_3.png" width="400">
<br>
Take the compose down and check volume persistence
<br>
<img src="screenshots/q7_4.png" width="400">
<br>

# Q8 - Kubernetes on minikube

### Kubernetes Setup and Verification

```bash
minikube start --driver=docker
minikube status
kubectl cluster-info
kubectl get nodes
kubectl get pods -A

kubectl create namespace capstone
kubectl get namespaces

minikube image load hello-app:v2
minikube image ls | grep hello-app
```

<br>
Output:
<br>
<img src="screenshots/q8_1.png" width="400">
<br>
<img src="screenshots/q8_2.png" width="400">
<br>

## Q9 -  Kubernetes containers

### Includes project folder with files

### deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: hello-app
spec:
  replicas: 2
  selector:
    matchLabels:
      app: hello-app
  template:
    metadata:
      labels:
        app: hello-app
    spec:
      containers:
        - name: hello-app
          image: hello-app:v2
          imagePullPolicy: IfNotPresent
          ports:
            - containerPort: 5000
          resources:
            requests:
              cpu: "100m"
              memory: "64Mi"
            limits:
              cpu: "500m"
              memory: "128Mi"
          readinessProbe:
            httpGet:
              path: /
              port: 5000
            initialDelaySeconds: 5
            periodSeconds: 10
          livenessProbe:
            httpGet:
              path: /
              port: 5000
            initialDelaySeconds: 10
            periodSeconds: 15
```

### service.yaml

```yaml
apiVersion: v1
kind: Service
metadata:
  name: hello-app-service
spec:
  type: NodePort
  selector:
    app: hello-app
  ports:
    - port: 5000
      targetPort: 5000
      nodePort: 30009
```

Output
<br>
Initialize<br>
<img src="screenshots/q9_1.png" width="400">
<br>
Deploynets<br>
<img src="screenshots/q9_2.png" width="400">
<br>
Application output<br>
<img src="screenshots/q9_3.png" width="400">
<br>
Created replicas, deleted one pod and it gets replaced<br>
<img src="screenshots/q9_4.png" width="400">
<br>
Create a new image tag from the existing image and update the deployement<br>
<img src="screenshots/q9_5.png" width="400">
<br>
Check rollout<br>
<img src="screenshots/q9_6.png" width="400">
<br>

# Q10 - Kubernetes volume

### pvc.yaml

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: hello-app-pvc
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

### deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: hello-app
spec:
  replicas: 1
  selector:
    matchLabels:
      app: hello-app
  template:
    metadata:
      labels:
        app: hello-app
    spec:
      securityContext:
        fsGroup: 1000
      containers:
        - name: hello-app
          image: hello-app:v2
          imagePullPolicy: IfNotPresent
          ports:
            - containerPort: 5000
          volumeMounts:
            - name: app-storage
              mountPath: /data
            - name: config-volume
              mountPath: /config
              readOnly: true
      volumes:
        - name: app-storage
          persistentVolumeClaim:
            claimName: hello-app-pvc
        - name: config-volume
          configMap:
            name: hello-app-config
```

### configmap.yaml

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: hello-app-config
data:
  app.txt: |
    Hello App Configuration
    Environment: Kubernetes
    Application: hello-app
```

<br>
Output
<br>
Initialize<br>
<img src="screenshots/q10_1.png" width="400">
<br>
Apply yaml files and kubectl get pv,pvc output<br>
<img src="screenshots/q10_2.png" width="400">
<br>
Application output: Before results<br>
<img src="screenshots/q10_3.png" width="400">
<br>
<img src="screenshots/q10_4.png" width="400">
<br>
After results<br>
<img src="screenshots/q10_5.png" width="400">
<br>

# Q11 - Ansible playground

### Includes project folder with files

### deploy.yml

```yaml
---
- name: Deploy Flask application using Ansible
  hosts: local
  become: false

  vars:
    app_dir: /home/aafrin/aafrin-devops/q11/app
    image_name: hello-app
    image_tag: v1
    container_name: hello-container
    app_port: 5002

  tasks:
    - name: Create application directory
      ansible.builtin.file:
        path: "{{ app_dir }}"
        state: directory
        mode: '0755'

    - name: Copy application files
      ansible.builtin.copy:
        src: ./app/
        dest: "{{ app_dir }}/"
        mode: '0644'

    - name: Build Docker image
      community.docker.docker_image:
        name: "{{ image_name }}"
        tag: "{{ image_tag }}"
        source: build
        build:
          path: "{{ app_dir }}"

    - name: Run application container
      community.docker.docker_container:
        name: "{{ container_name }}"
        image: "{{ image_name }}:{{ image_tag }}"
        state: started
        restart_policy: unless-stopped
        ports:
          - "{{ app_port }}:5000"

    - name: Check application URL
      ansible.builtin.uri:
        url: "http://localhost:{{ app_port }}"
        status_code: 200
      register: app_response
      retries: 5
      delay: 3
      until: app_response.status == 200
```

<br>
Output
<br>
Initialize<br>
<img src="screenshots/q11_1.png" width="400">
<br>
App creation<br>
<img src="screenshots/q11_2.png" width="400">
<br>
Validate inventory and syntax check<br>
Code: ansible-inventory -i inventory.ini --list<br>
Code: ansible-playbook -i inventory.ini deploy.yml --syntax-check<br>
<img src="screenshots/q11_3.png" width="400">
<br>
Run deployment<br>
Code: ansible-playbook -i inventory.ini deploy.yml<br>
<img src="screenshots/q11_4.png" width="400">
<br>
Verify application<br>
Code: docker ps<br>
Code: curl http://localhost:5002<br>
<img src="screenshots/q11_5.png" width="400">
<br>
Test idempotency<br>
Code: ansible-playbook -i inventory.ini deploy.yml<br>
<img src="screenshots/q11_6.png" width="400">
<br>
