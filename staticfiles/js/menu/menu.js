// menu.js - Interactive JavaScript for the menu

document.addEventListener('DOMContentLoaded', function() {
    console.log('menu.js: DOMContentLoaded fired.');

    const searchInput = document.getElementById('menu-search-input');
    const menuItemsList = document.getElementById('menu-items-list');

    console.log('menu.js: searchInput element:', searchInput);
    console.log('menu.js: menuItemsList element:', menuItemsList);

    if (searchInput && menuItemsList) {
        const menuItems = menuItemsList.querySelectorAll('.list-group-item');
        console.log('menu.js: Found menu items:', menuItems.length);

        searchInput.addEventListener('keyup', function() {
            console.log('menu.js: Keyup event fired.');
            const searchTerm = searchInput.value.toLowerCase();
            console.log('menu.js: Search term:', searchTerm);

            menuItems.forEach(function(item) {
                const itemNameInput = item.querySelector('input[name="name"]');
                const itemDescriptionTextarea = item.querySelector('textarea[name="description"]');

                const itemName = itemNameInput ? itemNameInput.value.toLowerCase() : '';
                const itemDescription = itemDescriptionTextarea ? itemDescriptionTextarea.value.toLowerCase() : '';

                const itemTextContent = item.textContent.toLowerCase();

                console.log('menu.js: Checking item:', itemName, 'Description:', itemDescription, 'TextContent:', itemTextContent);

                if (itemName.includes(searchTerm) || itemDescription.includes(searchTerm) || itemTextContent.includes(searchTerm)) {
                    item.style.display = 'flex'; // Show item
                    console.log('menu.js: Showing item:', itemName);
                } else {
                    item.style.display = 'none'; // Hide item
                    console.log('menu.js: Hiding item:', itemName);
                }
            });
        });

        // The form submission is already prevented by changing button type to 'button' and removing form method
        // No need for event.preventDefault() here anymore as the form won't submit by default
    }
});
