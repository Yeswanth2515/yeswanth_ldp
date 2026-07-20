import { useState } from "react";

type Employee = {
  id: number;
  name: string;
  role: string;
};

function UseStateDemo() {
  // Primitive States
  const [count, setCount] = useState(0);
  const [name, setName] = useState("Yeswanth");
  const [isLoggedIn, setIsLoggedIn] = useState(false);

  // Object 
  const [user, setUser] = useState({
    name: "Yeswanth",
    age: 22,
    city: "Rajahmundry",
  });

  // Array 
  const [fruits, setFruits] = useState([
    "Apple",
    "Banana",
  ]);

  // Array of Objects
  const [employees, setEmployees] = useState<Employee[]>([
    {
      id: 1,
      name: "Yeswanth",
      role: "Developer",
    },
    {
      id: 2,
      name: "Rahul",
      role: "Tester",
    },
  ]);

  // Nested Object
  const [student, setStudent] = useState({
    name: "Yeswanth",
    address: {
      city: "Rajahmundry",
      state: "Andhra Pradesh",
    },
  });

  return (
    <div style={{ padding: "20px" }}>
      <h1>useState Demo</h1>

      <hr />

      {/* Primitive State */}

      <h2>Primitive State</h2>

      <p>Count : {count}</p>

      <button onClick={() => setCount(prev => prev + 1)}>
        Increase
      </button>

      <button onClick={() => setCount(prev => prev - 1)}>
        Decrease
      </button>

      <p>Name : {name}</p>

      <button onClick={() => setName("Rahul")}>
        Change Name
      </button>

      <p>
        Login Status :
        {isLoggedIn ? " Logged In" : " Logged Out"}
      </p>

      <button onClick={() => setIsLoggedIn(prev => !prev)}>
        Toggle Login
      </button>

      <hr />

      {/* Object State */}

      <h2>Object State</h2>

      <p>Name : {user.name}</p>
      <p>Age : {user.age}</p>
      <p>City : {user.city}</p>

      <button
        onClick={() =>
          setUser({
            ...user,
            name: "Ravi",
          })
        }
      >
        Change Name
      </button>

      <button
        onClick={() =>
          setUser({
            ...user,
            city: "Hyderabad",
          })
        }
      >
        Change City
      </button>

      <hr />

      {/* Array State */}

      <h2>Array State</h2>

      {fruits.map((fruit, index) => (
        <p key={index}>{fruit}</p>
      ))}

      <button
        onClick={() =>
          setFruits([
            ...fruits,
            "Orange",
          ])
        }
      >
        Add Orange
      </button>

      <button
        onClick={() =>
          setFruits(
            fruits.filter(
              fruit => fruit !== "Banana"
            )
          )
        }
      >
        Remove Banana
      </button>

      <hr />

      {/* Array of Objects */}

      <h2>Employees</h2>

      {employees.map(emp => (
        <div key={emp.id}>
          <p>
            {emp.name} - {emp.role}
          </p>
        </div>
      ))}

      <button
        onClick={() =>
          setEmployees([
            ...employees,
            {
              id: 3,
              name: "Ravi",
              role: "Designer",
            },
          ])
        }
      >
        Add Employee
      </button>

      <button
        onClick={() =>
          setEmployees(
            employees.map(emp =>
              emp.id === 2
                ? {
                    ...emp,
                    role: "Senior Tester",
                  }
                : emp
            )
          )
        }
      >
        Promote Rahul
      </button>

      <button
        onClick={() =>
          setEmployees(
            employees.filter(
              emp => emp.id !== 1
            )
          )
        }
      >
        Remove Yeswanth
      </button>

      <hr />

      {/* Nested Object */}

      <h2>Nested Object</h2>

      <p>Name : {student.name}</p>

      <p>City : {student.address.city}</p>

      <p>State : {student.address.state}</p>

      <button
        onClick={() =>
          setStudent({
            ...student,
            address: {
              ...student.address,
              city: "Vijayawada",
            },
          })
        }
      >
        Change City
      </button>
    </div>
  );
}

export default UseStateDemo;