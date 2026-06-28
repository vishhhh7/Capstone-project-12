# Deploy Bus Booking Application on AWS 

## Overview

This project demonstrates the deployment of a Bus Booking Application on AWS using a three-tier architecture. The application is separated into frontend, backend, and database layers to improve scalability, maintainability, and security.

## Architecture

Users → Application Load Balancer → Frontend EC2 → Backend EC2 → Amazon RDS

## AWS Services Used

* Amazon EC2
* Amazon RDS (MySQL)
* Application Load Balancer (ALB)
* Security Groups

## Components

### Frontend Tier

* Hosted on Amazon EC2
* Apache Web Server
* Bus Booking User Interface

### Backend Tier

* Hosted on Amazon EC2
* Python Flask Application
* Booking and Search APIs

### Database Tier

* Amazon RDS MySQL
* Stores booking information and application data

## Features

* Bus Search
* Route Selection
* Seat Availability Display
* Ticket Booking
* Load Balanced Architecture
* Database Integration


## Deployment Steps

1. Create Amazon RDS MySQL Database
2. Launch Backend EC2 Instance
3. Install Python and Flask
4. Deploy Backend Application
5. Launch Frontend EC2 Instance
6. Install Apache Web Server
7. Deploy Frontend Application
8. Configure Security Groups
9. Create Target Group
10. Create Application Load Balancer
11. Register Frontend EC2
12. Test Application
