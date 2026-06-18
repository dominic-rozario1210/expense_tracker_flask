const loginForm=document.getElementById("login-form");

loginForm.addEventListener("submit",async(event) =>{

    event.preventDefault();

    const username=document.getElementById("username").value;
    const password=document.getElementById("password").value;

    try{
        const response=await fetch("/login_user",{
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                username,
                password
            })
        });
        if (!response.ok){
            throw new Error("server problem");
        }
        const data=await response.json();

        if (data.success){
            alert("login successful");
            window.location.href="/dashboard";
        }else{
            alert(data.message);
        }
    }catch(error) {
        console.error(error);
        alert("something went wrong.please try again.");
    }
});