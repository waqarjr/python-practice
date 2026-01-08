const fruits = ["apple", "banane ","Mango"];

for (let fruit of fruits) {
    console.log(fruit);
}

// const name = [{ name : "waqar", class :"BSCS"} ,{name : "Hanzala" , class :"MA"}];
const name = {name : "Hanzala" , class :"MA"}
for ( let names in name){
    console.log(names ,  names[name])
}

const user = {
  name: "Waqar",
  age: 25,
  city: "Lahore"
};

for (let key in user) {
  console.log(key, user[key]);
}