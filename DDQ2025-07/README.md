# Tableau Metadata API Beginner

## Overview
Introduction to the Tableau Metadata API for querying Tableau Cloud assets.

## Prerequisites
- Tableau Cloud instance
- PAT credentials with appropriate permissions

## Getting Started

### Authentication
Authenticate using your Tableau Cloud PAT credentials, stored in a .env file (See .env copy for required information).

### Key Concepts
- **Workbooks**: Published Tableau workbooks
- **Datasources**: Data sources connected to Tableau
- **Worksheets**: Individual sheets within workbooks
- **Users**: Tableau users and their permissions
- **Sites**: Tableau sites for multi-tenancy

## API Endpoints

### Query Examples
- Retrieve workbooks
- List datasources
- Get user information
- View connection details

## Common Use Cases
1. Auditing Tableau assets
2. Automated metadata extraction
3. Lineage tracking
4. Performance monitoring
5. Access control management

## Resources
- [Tableau Metadata API Documentation](https://help.tableau.com/current/api/metadata_api/en-us/index.html)
- [REST API Reference](https://help.tableau.com/current/api/rest_api/en-us/index.html)
