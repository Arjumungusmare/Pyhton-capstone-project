
import { Link } from "react-router";
import "../css/auth.css";
import { useState } from "react";
import { loginUser } from "../api/auth";

function Login() {

    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [message, setMessage] = useState("");

    async function handleLogin(e) {
        e.preventDefault();

        if (!email || !password) {
            setMessage("Please fill all fields!");
            return;
        }

        try {
            const result = await loginUser({
                email,
                password
            });

            sessionStorage.setItem("access_token", result.access_token);

            setMessage("Login successful!");

        } catch (error) {
            setMessage(error.message);
        }
    }

    return (
        <div className="auth-container">
            <div className="auth-card">
                <h2>Welcome Back</h2>
                <p>Login to your account</p>

                <form onSubmit={handleLogin}>
                    <input
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        type="email"
                        placeholder="Email Address"
                        required
                    />

                    <input
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                        type="password"
                        placeholder="Password"
                        required
                    />

                    <button type="submit">Login</button>
                </form>

                {message && <p>{message}</p>}

                <p>
                    Don't have an account?{" "}
                    <Link to="/signup">Sign Up</Link>
                </p>
            </div>
        </div>
    );
}

export default Login;
