import {Routes, Route, Navigate} from 'react-router'
import Login from './pages/Login'
import Signup from './pages/Signup';
function App(){
  return(
    <>
    <Routes>
      <Route path="/" element={<Navigate to="/login"/>}/>
      <Route path="/login" element={<Login />}/>
      <Route path="signup" element={<Signup/>}/>
    </Routes>
    </> 
  )
}

export default App;