const registerForm=document.getElementById("register-form");

registerForm.addEventListener("submit",async(event)=>{
    event.preventDefault();

    const username=document.getElementById("username").value;
    const password=document.getElementById("password").value;

    try {
        const response=await fetch("/register_user",{
            method:"POST",

            headers:{
               "Content-Type":"application/json"
            },
            body:JSON.stringify({
               username:username,
               password:password
            })
        });
        if (! response.ok){
            throw new Error("server problem");
        }

        const data = await response.json();

        if (data.success){
            alert("registration successful");
            window.location.href="/login";
        }else{
            alert(data.message)
        }

    }catch(error){
        console.error(error);
        alert("something went wrong.please try again.");
    }

});