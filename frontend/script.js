const backendUrl = "http://localhost:5100";

async function fetchUsers() {
  const res = await fetch(`${backendUrl}/users`);
  const users = await res.json();
  document.getElementById('allUsers').innerHTML =
    users.map(u => `<li>${u.name} (${u.email}) - ${u.contract_end}</li>`).join('');
}

async function fetchExpiring() {
  const res = await fetch(`${backendUrl}/users/expiring-contracts`);
  const users = await res.json();
  document.getElementById('expiringUsers').innerHTML =
    users.map(u => `<li>${u.name} (${u.email}) - ${u.contract_end}</li>`).join('');
}

async function addUser() {
  const name = document.getElementById('name').value;
  const email = document.getElementById('email').value;
  const contract_end = document.getElementById('contract_end').value;

  await fetch(`${backendUrl}/users`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name, email, contract_end })
  });

  if (res.status === 400) {
    const data = await res.json();
    alert(data.error); 
    return;
  }

  fetchUsers();
  fetchExpiring();
}

fetchUsers();
fetchExpiring();

