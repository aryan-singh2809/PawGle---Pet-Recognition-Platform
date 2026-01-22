<div align="center">
  <h1>🐾 PawGle</h1>
  <p><strong>Animal Biometric Identification System Using Image Processing</strong></p>
  <p>A full-stack web application for pet identification, registration, and lost/found pet management using advanced image recognition powered by ArcFace deep learning.</p>
  
  ![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
  ![Django](https://img.shields.io/badge/Django-5.1-green?logo=django)
  ![Next.js](https://img.shields.io/badge/Next.js-15-black?logo=next.js)
  ![TensorFlow](https://img.shields.io/badge/TensorFlow-2.18-orange?logo=tensorflow)
  ![License](https://img.shields.io/badge/License-MIT-yellow)
</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [System Architecture](#-system-architecture)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Machine Learning Model](#-machine-learning-model)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

**PawGle** is an innovative animal biometric identification platform that leverages cutting-edge deep learning technology to identify and track pets. The system uses **ArcFace** (Additive Angular Margin Loss) for facial recognition adapted for animal identification, enabling pet owners to register their pets and find them if lost.

### Problem Statement
Pet homelessness and lost pets are significant challenges worldwide. Traditional methods of pet identification (tags, microchips) have limitations. PawGle addresses this by providing:
- Visual identification using AI-powered image recognition
- A centralized database for pet registration
- Real-time lost & found pet reporting with geolocation

---

## ✨ Features

### 🔐 User Authentication
- Secure user registration and login
- JWT-based authentication with refresh tokens
- Protected routes and API endpoints

### 🐕 Pet Management
- Register pets with detailed information (name, breed, type, category)
- Upload multiple pet images for better recognition accuracy
- Edit and delete pet profiles
- Public/Private pet profile visibility settings

### 🔍 AI-Powered Pet Search
- Upload an image to find matching pets in the database
- ArcFace-based feature extraction for accurate identification
- Similarity scoring with adjustable thresholds
- Search across both registered pets and lost/found reports

### 📍 Lost & Found System
- Report lost or found pets with geolocation
- Interactive map view of all lost/found pets (Leaflet integration)
- Real-time status updates (Lost → Found → Resolved)
- Image-based matching for lost pets

### 📧 Secure Communication
- Anonymous messaging between pet finders and owners
- Email-based conversation threading
- Optional contact information sharing with consent
- Email notifications for pet-related updates

### 🎨 Image Editor
- Built-in pet image editor using Fabric.js
- Background removal capabilities
- Save and manage edited images

### 🌓 UI/UX Features
- Dark/Light theme toggle
- Responsive design for all devices
- Animated components with Framer Motion
- Modern UI with Tailwind CSS

---

## 🛠 Tech Stack

### Backend
| Technology | Purpose |
|------------|---------|
| **Django 5.1** | Web framework |
| **Django REST Framework** | API development |
| **SimpleJWT** | JWT authentication |
| **SQLite** | Database (dev) |
| **TensorFlow 2.18** | Deep learning framework |
| **Keras** | Neural network API |
| **OpenCV** | Image processing |
| **NumPy/SciPy** | Numerical computing |

### Frontend
| Technology | Purpose |
|------------|---------|
| **Next.js 15** | React framework |
| **React 18** | UI library |
| **Tailwind CSS** | Styling |
| **Framer Motion** | Animations |
| **Leaflet** | Interactive maps |
| **Fabric.js** | Image editing |
| **Axios** | HTTP client |
| **React Icons** | Icon library |

### Machine Learning
| Technology | Purpose |
|------------|---------|
| **ArcFace** | Face/Animal recognition |
| **TensorFlow/Keras** | Model training & inference |
| **Custom CNN** | Feature extraction |

---

## 🏗 System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT (Next.js)                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │   Auth UI   │  │  Dashboard  │  │   Pet Management UI     │  │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘  │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │  Map View   │  │ Image Editor│  │   Lost/Found Reports    │  │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼ REST API (HTTP/JSON)
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND (Django)                            │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │                 Django REST Framework                    │    │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────────┐  │    │
│  │  │   Auth   │ │   Pets   │ │ Locations│ │   Search   │  │    │
│  │  └──────────┘ └──────────┘ └──────────┘ └────────────┘  │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              │                                   │
│  ┌───────────────────────────┴───────────────────────────┐      │
│  │              ML Module (TensorFlow/ArcFace)            │      │
│  │  ┌─────────────────┐    ┌─────────────────────────┐   │      │
│  │  │ Feature Extract │    │   Similarity Matching   │   │      │
│  │  └─────────────────┘    └─────────────────────────┘   │      │
│  └───────────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                        DATABASE (SQLite)                         │
│  ┌──────────┐ ┌──────────┐ ┌────────────┐ ┌────────────────┐   │
│  │  Users   │ │   Pets   │ │  Locations │ │  Conversations │   │
│  └──────────┘ └──────────┘ └────────────┘ └────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Installation

### Prerequisites
- Python 3.10 or higher
- Node.js 18 or higher
- npm or yarn
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/pawgle.git
cd pawgle
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd PawGleBackend

# Create virtual environment
python -m venv pawgle_env

# Activate virtual environment
# Windows:
pawgle_env\Scripts\activate
# macOS/Linux:
source pawgle_env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start the development server
python manage.py runserver
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd PawGleFrontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

### 4. Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

---

## ⚙️ Configuration

### Backend Environment Variables
Create a `.env` file in `PawGleBackend/`:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Email Configuration
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=your-email@gmail.com

# Site URL
SITE_URL=http://localhost:3000
```

### Frontend Environment Variables
Create a `.env.local` file in `PawGleFrontend/`:

```env
NEXT_PUBLIC_BACKEND_API_PORT=http://localhost:8000
NEXT_PUBLIC_GOOGLE_MAPS_API_KEY=your-google-maps-api-key
```

---

## 📖 Usage

### Registering a Pet
1. Create an account or log in
2. Navigate to Dashboard
3. Click "Add Pet"
4. Fill in pet details (name, type, breed, category)
5. Upload multiple images of your pet
6. Submit to register

### Searching for a Pet
1. Navigate to the Search feature
2. Upload an image of the pet you're looking for
3. The system will return matching pets with similarity scores
4. Results include both registered pets and lost/found reports

### Reporting a Lost/Found Pet
1. Go to the "Report" section
2. Select "Lost" or "Found"
3. Provide pet details and upload an image
4. Mark the location on the map
5. Add contact information
6. Submit the report

### Contacting Pet Owners
1. Find a matching pet in search results or map
2. Click "Contact Owner"
3. Send a message (anonymous communication)
4. Owner receives email notification
5. Both parties can optionally share contact info

---

## 🔌 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Register new user |
| POST | `/api/auth/login/` | User login |
| GET | `/api/auth/profile/` | Get user profile |

### Pet Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/pets/add/` | Add new pet |
| GET | `/api/auth/pets/public/` | Get public pets |
| PUT | `/api/auth/pets/<id>/edit/` | Edit pet |
| DELETE | `/api/auth/pets/<id>/delete/` | Delete pet |
| POST | `/api/auth/pets/search/` | Search pet by image |

### Lost & Found
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/pets/locations/report/` | Report lost/found pet |
| GET | `/api/auth/pets/locations/` | List all locations |
| GET | `/api/auth/pets/locations/lost/` | List lost pets |
| GET | `/api/auth/pets/locations/found/` | List found pets |
| POST | `/api/auth/pets/locations/<id>/status/` | Update pet status |

### Statistics
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/auth/pets/count/` | Get total pet count |
| GET | `/api/auth/users/count/` | Get total user count |

---

## 🧠 Machine Learning Model

### ArcFace Architecture
PawGle uses a custom implementation of **ArcFace** (Additive Angular Margin Loss) for pet identification:

```
Input Image (224x224x3)
        │
        ▼
┌───────────────────┐
│   CNN Backbone    │
│   (Feature Map)   │
└───────────────────┘
        │
        ▼
┌───────────────────┐
│ Embedding Layer   │
│  (512-D Vector)   │
└───────────────────┘
        │
        ▼
┌───────────────────┐
│  ArcFace Layer    │
│ (Angular Margin)  │
└───────────────────┘
        │
        ▼
   Classification
```

### Key Features
- **L2 Normalization**: Embeddings are normalized for consistent comparison
- **Cosine Similarity**: Used for matching pet features (threshold: 0.7)
- **Multi-image Support**: Multiple images per pet improve recognition accuracy

### Model Files
- `models/cat_dog_model.keras` - Pre-trained ArcFace model
- `models/predict.py` - Feature extraction and comparison functions

---

## 📁 Project Structure

```
PR_201(new)/
├── PawGleBackend/
│   ├── accounts/
│   │   ├── models.py          # Database models
│   │   ├── views.py           # API views
│   │   ├── serializers.py     # DRF serializers
│   │   ├── urls.py            # URL routing
│   │   └── emails/            # Email templates
│   ├── animal/
│   │   ├── settings.py        # Django settings
│   │   └── urls.py            # Main URL config
│   ├── models/
│   │   ├── cat_dog_model.keras # ML model
│   │   └── predict.py         # Prediction functions
│   ├── media/                 # Uploaded images
│   ├── requirements.txt       # Python dependencies
│   └── manage.py
│
├── PawGleFrontend/
│   ├── app/
│   │   ├── page.js            # Home page
│   │   ├── layout.js          # Root layout
│   │   ├── dashboard/         # Dashboard pages
│   │   ├── pet/               # Pet-related pages
│   │   ├── login/             # Authentication
│   │   ├── user/              # User profile
│   │   └── fun/               # Fun features
│   ├── components/
│   │   ├── Dashboard.js       # Dashboard component
│   │   ├── Map.js             # Map component
│   │   ├── navbar.js          # Navigation
│   │   └── ui/                # UI components
│   ├── public/                # Static assets
│   ├── package.json           # Node dependencies
│   └── tailwind.config.js     # Tailwind config
│
└── README.md
```

---

## 📸 Screenshots

### Home Page
*Modern landing page with search functionality and statistics*

### Dashboard
*Pet management dashboard with registered pets grid*

### Map View
*Interactive map showing lost and found pets with markers*

### Pet Search
*AI-powered image search with similarity matching*

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use ESLint for JavaScript/React code
- Write meaningful commit messages
- Add tests for new features

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Authors

- **Your Name** - *Initial work* - [GitHub Profile](https://github.com/yourusername)

---

## 🙏 Acknowledgments

- [ArcFace Paper](https://arxiv.org/abs/1801.07698) - Deng et al.
- [TensorFlow](https://www.tensorflow.org/) - ML Framework
- [Next.js](https://nextjs.org/) - React Framework
- [Django REST Framework](https://www.django-rest-framework.org/) - API Development

---

<div align="center">
  <p>Made with ❤️ for pet lovers everywhere</p>
  <p>⭐ Star this repo if you find it helpful!</p>
</div>
