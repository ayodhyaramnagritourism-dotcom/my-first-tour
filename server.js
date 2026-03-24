const express = require('express');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

// TEST ROUTE
app.get('/', (req, res) => {
    res.send('Server is running 🚀');
});

// LOGIN
app.post('/login', (req, res) => {
    const { email, password } = req.body;
    res.json({ success: true, message: "Login successful" });
});

// SIGNUP
app.post('/signup', (req, res) => {
    const { name, email } = req.body;
    res.json({ success: true, message: "Signup successful" });
});

// BOOKING
app.post('/book', (req, res) => {
    const { destination, date } = req.body;
    res.json({ success: true, message: "Booking received" });
});

const PORT = 8000;
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));