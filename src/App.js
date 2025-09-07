import { useState } from 'react';
import './App.css';
import axios from 'axios';


function App() {
  const [review,setReview] = useState('');
  const [sentiment,setSentiment] = useState({
    "sentiment":""
  });
  async function handleButtonClick(){
  try {
  const sendData = await axios.post("http://localhost:3002/",{"review":review});
    setSentiment(sendData.data);
    setTimeout(()=>{
      setSentiment({
    "sentiment":""
  });
  setReview("")
    },3000)
  } catch (error) {
    console.log("API ERROR: ",error);
  }
  }

  return (
    <div className="App">
      <div>
        <h1>Welcome to Movie 🎞️ Review Sentiment Analyser</h1>
      </div>
      <div className="container">
        <textarea placeholder='Enter your Review here....' value={review} onChange={(e)=>{setReview(e.target.value)}}></textarea>      
        <button onClick={handleButtonClick} disabled={review.trim() === ""}>Submit Review</button>
        {/* {sentiment.sentiment == "positive" ?
          <h2>POSITIVE☺️</h2>:
          <h2>NEGATIVE🥲</h2>
        } */}
        <h2>{sentiment.sentiment.toUpperCase()}</h2>
      </div>
      <div></div>
    </div>
  );
}

export default App;
