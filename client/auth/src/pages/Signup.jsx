
import { Link } from "react-router";
import "../css/auth.css";
import { useState } from "react";

function Signup() {

    const [name, setName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [confirmPassword, setConfirmPassword] = useState("");
    const [message, setMessage] = useState("");

    function handleSignup(e){
        e.preventDefault();
        if(password !== confirmPassword){
        setMessage("Passwords do not match!")
        return;
    }
    setMessage("Password matched! Form submitted.");
    }

    return (
        <div className="auth-container">
            <div className="auth-card">
                <h2>Create Account</h2>
                <p>Sign up to get started</p>

                <form onSubmit={handleSignup}>
                    <input value={name} onChange={(e) => setName(e.target.value)} type="text" placeholder="Full Name" required/>
                    <input value={email} onChange={(e) => setEmail(e.target.value)} type="email" placeholder="Email Address" required/>
                    <input value={password} onChange={(e) => setPassword(e.target.value)} type="password" placeholder="Password" required/>
                    <input value={confirmPassword} onChange={(e) => setConfirmPassword(e.target.value)} type="password" placeholder="Confirm Password" required/>
                    <button type="submit">Sign Up</button>
                </form>
                {message && <p>{message}</p>}
                <p>Already have an account?{" "}
                  <Link to="/login">Login</Link>
                </p>
            </div>
        </div>
    );
}

export default Signup;
