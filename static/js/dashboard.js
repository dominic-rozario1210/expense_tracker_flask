
const transactionForm=document.getElementById("transaction-form")

transactionForm.addEventListener("submit", async(event) =>{
    event.preventDefault();

    const amount=document.getElementById("amount").value;
    const category=document.getElementById("category").value;
    
    const type=document.getElementById("type").value;
    const description=document.getElementById("description").value;
    const transaction_date=document.getElementById("transaction_date").value;

    const url= editTransactionId
        ? `/update_transaction/${editTransactionId}`
        :"/add_transaction";

    const method=editTransactionId
        ? "PUT"
        :"POST";


    const response=await fetch(url,{
        method:method,
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            amount:amount,
            category:category,
            type:type,
            description:description,
            transaction_date:transaction_date
        })
    });
    const data= await response.json();

    alert(data.message);

    editTransactionId=null;

    loadTransactions();
    loadSummary();

    transactionForm.reset();

});

async function loadTransactions(){
    const response= await fetch("/get_transactions");

    const transactions= await response.json();

    const filterType=document.getElementById("filter-type").value;

    const searchText=document.getElementById("search-input").value.toLowerCase();
     
    const transactionList=document.getElementById("transaction-list");
    
    transactionList.innerHTML="";

    let filteredTransactions=transactions.filter(transaction => {
    
       const matchesType=
          filterType === "all"||
          transaction.type === filterType;

        const matchesSearch =
           transaction.category
              .toLowerCase()
              .includes(searchText);

        return matchesType && matchesSearch
    });
        
    filteredTransactions.forEach((transaction) => {
        transactionList.innerHTML +=`
        <p>
           Amount: ${transaction.amount}
           <br>
           Category: ${transaction.category}
           <br>
           type: ${transaction.type}
           <br>
           description: ${transaction.description}
           <br>
           transaction_date: ${transaction.transaction_date}
           <br>

           <button onclick="editTransaction(${transaction.id})"">Edit</button>

           <button onclick="deleteTransaction(${transaction.id})">Delete</button>
        </p>
        <hr>
        `;
        
    });

}
loadTransactions();

async function deleteTransaction(id){
    
    const response= await fetch(`/delete_transaction/${id}`,{
        method:"DELETE"
    });

    const data=await response.json();
    alert(data.message);

    loadTransactions();
    loadSummary();
}

let editTransactionId=null;
async function editTransaction(id){

    const response=await fetch("/get_transactions");
    const transactions= await response.json();
    

    const transaction=transactions.find(
        transaction =>transaction.id === id
    );
    document.getElementById("amount").value=transaction.amount;

    document.getElementById("category").value=transaction.category;

    document.getElementById("type").value=transaction.type;

    document.getElementById("description").value=transaction.description;

    const date= new Date(transaction.transaction_date);

    document.getElementById("transaction_date").value=date.toISOString().split("T")[0];

    editTransactionId=id;

}

async function loadSummary(){
    const response = await fetch("/get_summary");

    const data= await response.json();

    document.getElementById("total-income").textContent=`₹${data.total_income}`;

    document.getElementById("total-expense").textContent=`₹${data.total_expense}`;

    document.getElementById("balance").textContent=`₹${data.balance}`;

}
loadSummary();
document
    .getElementById("filter-type")
    .addEventListener("change", loadTransactions);
document
    .getElementById("search-input")
    .addEventListener("input",loadTransactions);