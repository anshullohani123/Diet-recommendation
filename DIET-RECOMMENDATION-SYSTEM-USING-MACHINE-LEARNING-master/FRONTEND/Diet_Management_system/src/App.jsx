import React, { useState } from 'react';
import './App.css'; 

const App = () => {
  const [selectedFoods, setSelectedFoods] = useState([]);
  const [recommendation, setRecommendation] = useState(null);
  const [health_goal, setHealthGoal] = useState('');
  const [age, setAge] = useState('');
  const [weight, setWeight] = useState('');
  const [height, setHeight] = useState('');
  const [activity_level, setActivityLevel] = useState('');
  const [diet_preference, setDietPreference] = useState('');

  const handleAddFood = (food) => {
    setSelectedFoods([...selectedFoods, food]);
  };

  const handleRemoveFood = (food) => {
    setSelectedFoods(selectedFoods.filter(item => item !== food));
  };

  const fetchRecommendation = async () => {
    try {
      console.log({ age, diet_preference, health_goal });
      const response = await fetch('http://127.0.0.1:8000/recommend/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          age,weight,height,diet_preference,health_goal,activity_level
        })
      });
      const data = await response.json();
      setRecommendation(data);
    } catch (error) {
      console.error('Error fetching recommendation:', error);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>DIET RECOMMENDATION SYSTEM</h1>
        <p>Optimize your diet based on your nutritional needs and health goals.</p>
      </header>

      <main>
        <section className="user-details">
          <h2>Input Your Details</h2>
          <label>
            Age:
            <input type="number" value={age} onChange={(e) => setAge(e.target.value)} />
          </label>
          <label>
            Weight (kg):
            <input type="number" value={weight} onChange={(e) => setWeight(e.target.value)} />
          </label>
          <label>
            Height (cm):
            <input type="number" value={height} onChange={(e) => setHeight(e.target.value)} />
          </label>
          <label>
            Activity Level:
            <select value={activity_level} onChange={(e) => setActivityLevel(e.target.value)}>
              <option value="">-- Select Activity Level --</option>
              <option value="sedentary">Sedentary</option>
              <option value="light">Light Activity</option>
              <option value="moderate">Moderate Activity</option>
              <option value="very_active">Very Active</option>
            </select>
          </label>
          <label>
            Diet Preference:
            <select value={diet_preference} onChange={(e) => setDietPreference(e.target.value)}>
              <option value="">-- Select Diet Preference --</option>
              <option value="vegetarian">Vegetarian</option>
              <option value="Non Veg">Non Vegetarian</option>
              <option value="fruits">Fruits</option>
              <option value="dairy">Dairy</option>
              <option value="snacks">Snacks</option>
              <option value="beverages">Beverages</option>
            </select>
          </label>
        </section>

       <section className="food-selection">
          <h2>Select Foods</h2>
          <input
            type="text"
            placeholder="Search for foods..."
            onKeyDown={(e) => {
              if (e.key === 'Enter') {
                handleAddFood(e.target.value);
                e.target.value = '';
              }
            }}
          />
          <ul>
            {selectedFoods.map((food, index) => (
              <li key={index}>
                {food} <button onClick={() => handleRemoveFood(food)}>Remove</button>
              </li>
            ))}
          </ul>
        </section>

        <section className="health-goal">
          <h2>Set Your Health Goal</h2>
          <select value={health_goal} onChange={(e) => setHealthGoal(e.target.value)}>
            <option value="">-- Select Goal --</option>
            <option value="weight_loss">Weight Loss</option>
            <option value="weight_gain">Weight Gain</option>
            <option value="maintain">Maintain Weight</option>
          </select>
        </section>

     
      </main>
      <div className='rec'>
      <section className="recommendation">
      <button onClick={fetchRecommendation}>Get Recommendation</button>

      {recommendation && recommendation.length > 0 ? (
    <div>
      <h2>Recommended Diet Food</h2>
      <ul>
        {recommendation.map((item, index) => (
          <li key={index}>
            <strong>{item.name}</strong>
            <p>
              Caloric Value: {item.caloric_value.toFixed(2)} kcal
            </p>
          </li>
        ))}
      </ul>
    </div>
  ) : recommendation ? (
    <p>No recommendations found. Please check your input.</p>
  ) : null}
</section>
        </div>

      <footer>
        <p>Powered by Machine Learning Model and Nutrition Science</p>
      </footer>
    </div>
  );
};

export default App;
