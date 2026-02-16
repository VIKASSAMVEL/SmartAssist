# SmartAssist Mobile AI Helpdesk

User-friendly mobile application for instant enterprise IT support.

## Prerequisites
- Python 3.9+
- Node.js & npm
- Genymotion/Android Studio Emulator or Expo Go on physical device

## Backend Setup
1. Navigate to `backend` directory:
   ```bash
   cd backend
   ```
2. Create virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the server:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## Mobile App Setup
1. Navigate to `mobile` directory:
   ```bash
   cd mobile
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the app:
   ```bash
   npx expo start
   ```
4. Press `a` for Android Emulator, `i` for iOS Simulator, or scan QR code with Expo Go.

## Configuration
- **API URL**: If testing on physical device, update `API_URL` in `mobile/screens/LoginScreen.js` and `mobile/screens/ChatScreen.js` with your computer's local IP address (e.g., `http://192.168.1.5:8000`).
- **Knowledge Base**: Add text files to `backend/data/knowledge` to expand the AI's knowledge.
