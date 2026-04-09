# Google Dork Generator

A browser-based query builder for advanced Google search operations. This tool automates the construction of complex dorks to identify exposed files, misconfigured directories, and sensitive data.

### [Live Tool Link](https://theosintvault.io)

### Functionality
*   **Targeting:** Limit searches to specific domains or Top-Level Domains (TLDs).
*   **File Filtering:** Construction of `filetype:` and `ext:` parameters for PDFs, config files, logs, and backups.
*   **Directory Discovery:** Queries optimized for `intitle:index.of` and `parent directory` identifiers.
*   **Text & URL Search:** Filtering by `inurl:` and `intext:` for specific keywords or sensitive path strings.

### Technical Notes
This is a client-side tool. It constructs the search string based on user input and provides a direct URI to Google Search results. No data is stored or processed on the backend.

### Part of The OSINT Vault
This generator is part of a larger suite of investigative tools.
Website: [theosintvault.io](https://theosintvault.io)
