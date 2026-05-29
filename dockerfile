# Use official Nginx image
FROM nginx:alpine

# Copy website files to nginx directory
COPY . /usr/share/nginx/html

# Expose port 84
EXPOSE 84