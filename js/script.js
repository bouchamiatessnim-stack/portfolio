
function verifier() {

    var nom = document.getElementById("nom").value;
    var email = document.getElementById("email").value;
    var sujet = document.getElementById("sujet").value;
    var message = document.getElementById("message").value;

    if (nom == "" || email == "" || sujet == "" || message == "") {
        alert("Veuillez remplir tous les champs.");
        return false;
    }

    if (nom.length < 3) {
        alert("Nom invalide !");
        return false;
    }

    if (email.indexOf("@") == -1) {
        alert("Adresse email invalide !");
        return false;
    }

    if (message.length < 10) {
        alert("Le message est trop court !");
        return false;
    }

    alert("Formulaire envoyé avec succès !");
    return true;
}