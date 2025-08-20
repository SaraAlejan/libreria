const apiUrl = 'http://127.0.0.1:8000/api/books/';

        async function registrarLibro() {
            const titulo = document.getElementById('titulo').value.trim();
            const autor = document.getElementById('autor').value.trim();
            const anio = document.getElementById('anio').value;

            if (!titulo || !autor || !anio) {
                alert("Todos los campos son obligatorios.");
                return;
            }

            const res = await fetch(apiUrl, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ titulo, autor, anio })
            });

            if (res.ok) {
                document.getElementById('titulo').value = '';
                document.getElementById('autor').value = '';
                document.getElementById('anio').value = '';
                mostrarLibros();
            } else {
                const data = await res.json();
                alert("Error: " + JSON.stringify(data));
            }
        }

        async function mostrarLibros() {
            const query = document.getElementById('busqueda').value.trim();
            let url = apiUrl;
            if (query) url += `?q=${query}`;

            const res = await fetch(url);
            const data = await res.json();
            const tabla = document.getElementById('tablaLibros');
            tabla.innerHTML = '';
            data.forEach(book => {
                tabla.innerHTML += `<tr>
                    <td>${book.titulo}</td>
                    <td>${book.autor}</td>
                    <td>${book.anio}</td>
                </tr>`;
            });
        }

    mostrarLibros();