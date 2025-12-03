// LOAD ALL PLACES
async function loadPlaces() {

    let res = await fetch("/api/place/");
    let result = await res.json();

    if (!result.status) return;

    let tbody = document.querySelector("#placeTable tbody");
    tbody.innerHTML = "";

    result.data.forEach(item => {
        tbody.innerHTML += `
            <tr>
                <td>${item.place}</td>
                <td>${item.package_days}</td>
                <td>${item.price}</td>
                <td>${item.per_person}</td>
                <td>${item.incharge_name}</td>
                <td>${item.incharge_contact}</td>
                <td>
                    <button class="add-btn" onclick="openEdit(${item.id})">Edit</button>
                    <button class="add-btn" onclick="openDelete(${item.id})">Delete</button>
                </td>
            </tr>
        `;
    });
}

window.onload = loadPlaces;


// OPEN ADD MODAL
document.getElementById("addOpenBtn").onclick = () => {
    document.getElementById("addModal").classList.remove("hidden");
};

// CLOSE ADD MODAL
document.getElementById("addCloseBtn").onclick = () => {
    document.getElementById("addModal").classList.add("hidden");
};


// SUBMIT ADD FORM
document.getElementById("addSubmit").onclick = async () => {

    let data = {
        place: document.getElementById("place").value.trim(),
        package_days: document.getElementById("days").value,
        price: document.getElementById("price").value,
        per_person: document.getElementById("per_person").value,
        incharge_name: document.getElementById("incharge").value.trim(),
        incharge_contact: document.getElementById("contact").value.trim()
    };

    let res = await fetch("/api/place/", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    let result = await res.json();

    if (result.status) {
        document.getElementById("msg").innerHTML =
            "<div class='success-popup animate-pop'>Place Added!</div>";

        setTimeout(() => {
            loadPlaces();
            document.getElementById("addModal").classList.add("hidden");
        }, 600);
    }
    else {
        document.getElementById("msg").innerHTML =
            "<div class='error-popup animate-shake'>" + JSON.stringify(result.errors) + "</div>";
    }
};

// EDIT MODEL
async function openEdit(id) {

    let res = await fetch(`/api/place/${id}/`);
    let result = await res.json();

    if (!result.status) return alert("Record not found!");

    let d = result.data;

    // Pre-fill edit modal fields
    document.getElementById("edit_place").value = d.place;
    document.getElementById("edit_days").value = d.package_days;
    document.getElementById("edit_price").value = d.price;
    document.getElementById("edit_per_person").value = d.per_person;
    document.getElementById("edit_incharge").value = d.incharge_name;
    document.getElementById("edit_contact").value = d.incharge_contact;

    document.getElementById("editModal").dataset.id = id;
    document.getElementById("editModal").classList.remove("hidden");
}


document.getElementById("editSubmit").onclick = async () => {

    let id = document.getElementById("editModal").dataset.id;

    let data = {
        place: document.getElementById("edit_place").value.trim(),
        package_days: document.getElementById("edit_days").value,
        price: document.getElementById("edit_price").value,
        per_person: document.getElementById("edit_per_person").value,
        incharge_name: document.getElementById("edit_incharge").value.trim(),
        incharge_contact: document.getElementById("edit_contact").value.trim()
    };

    let res = await fetch(`/api/place/${id}/`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    let result = await res.json();

    if (result.status) {
        alert("Place Updated!");
        loadPlaces();
        document.getElementById("editModal").classList.add("hidden");
    }
    else {
        alert(JSON.stringify(result.errors));
    }
};


let deleteId = null;

function openDelete(id) {
    deleteId = id;
    document.getElementById("deleteModal").classList.remove("hidden");
}

// Confirm delete
document.getElementById("confirmDelete").onclick = async () => {
    let res = await fetch(`/api/place/${deleteId}/`, {
        method: "DELETE"
    });

    let result = await res.json();

    if (result.status) {
        alert("Deleted Successfully!");
        loadPlaces();
    }
    document.getElementById("deleteModal").classList.add("hidden");
};

// Cancel Delete
document.getElementById("cancelDelete").onclick = () => {
    document.getElementById("deleteModal").classList.add("hidden");
};


// LOGOUT BUTTON
document.getElementById("logoutBtn").onclick = () => {
    window.location.href = "/login/";
};
