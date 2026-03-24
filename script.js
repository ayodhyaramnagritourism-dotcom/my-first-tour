function toggleMenu() {
    document.querySelector('.nav-links').classList.toggle('active');
}

// ===== LOCAL STORAGE FUNCTIONS =====
function saveLocalUser(user) {
    const users = JSON.parse(localStorage.getItem('tourUsers') || '[]');

    // check duplicate email
    const exists = users.find(u => u.email === user.email);
    if (exists) {
        alert("User already exists!");
        return false;
    }

    users.push(user);
    localStorage.setItem('tourUsers', JSON.stringify(users));
    return true;
}

function findLocalUser(email, password) {
    const users = JSON.parse(localStorage.getItem('tourUsers') || '[]');
    return users.find(u => u.email === email && u.password === password);
}

// ===== MAIN =====
document.addEventListener('DOMContentLoaded', () => {

    // ===== LOGIN =====
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', (e) => {
            e.preventDefault();

            const email = document.getElementById('email').value.trim();
            const password = document.getElementById('password').value.trim();

            if (!email || !password) {
                alert("Please fill all fields");
                return;
            }

            const user = findLocalUser(email, password);

            if (user) {
                localStorage.setItem("loggedInUser", email);
                alert("Login successful!");
                window.location.href = "index.html";
            } else {
                alert("Invalid email or password");
            }
        });
    }

    // ===== SIGNUP =====
    const signupForm = document.getElementById('signupForm');
    if (signupForm) {
        signupForm.addEventListener('submit', (e) => {
            e.preventDefault();

            const name = document.getElementById('name').value.trim();
            const email = document.getElementById('email').value.trim();
            const phone = document.getElementById('phone').value.trim();
            const password = document.getElementById('password').value.trim();

            // validation
            if (!name || !email || !phone || !password) {
                alert("Please fill all fields");
                return;
            }

            if (phone.length !== 10) {
                alert("Enter valid 10-digit phone number");
                return;
            }

            if (password.length < 6) {
                alert("Password must be at least 6 characters");
                return;
            }

            const success = saveLocalUser({ name, email, phone, password });

            if (success) {
                alert("Signup successful!");
                window.location.href = "login.html";
            }
        });
    }

    // ===== BOOKING =====
    const bookingForm = document.getElementById('bookingForm');
    if (bookingForm) {
        bookingForm.addEventListener('submit', (e) => {
            e.preventDefault();

            const name = document.getElementById('name').value.trim();
            const phone = document.getElementById('phone').value.trim();
            const destination = document.getElementById('destination').value;
            const date = document.getElementById('date').value;
            const guests = document.getElementById('guests').value;

            // validation
            if (!name || !phone || !destination || !date || !guests) {
                alert("Please fill all details");
                return;
            }

            if (phone.length !== 10) {
                alert("Enter valid phone number");
                return;
            }

            // WhatsApp message
            const message = `New Booking Request:
Name: ${name}
Phone: ${phone}
Destination: ${destination}
Date: ${date}
Guests: ${guests}`;

            const whatsappURL = `https://wa.me/917607745628?text=${encodeURIComponent(message)}`;

            // open WhatsApp
            window.open(whatsappURL, '_blank');

            alert("Redirecting to WhatsApp...");
        });
    }

});
