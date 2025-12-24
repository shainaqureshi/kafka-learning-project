# Apache Atlas Setup Guide for Windows

## Prerequisites
- Windows 10/11 Pro, Enterprise, or Education (64-bit)
- At least 8GB RAM (16GB recommended)
- 20GB free disk space
- Administrator access

## Step 1: Install Docker Desktop for Windows

### Download and Install
1. Go to [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop/)
2. Click "Download for Windows"
3. Run the installer (`Docker Desktop Installer.exe`)
4. Follow the installation wizard:
   - Enable WSL 2 (Windows Subsystem for Linux) when prompted
   - Enable Hyper-V if required
5. Restart your computer when prompted

### Verify Installation
Open PowerShell and run:
```powershell
docker --version
docker-compose --version
```

You should see version information for both commands.

### Start Docker Desktop
- Launch Docker Desktop from the Start menu
- Wait for the Docker icon in the system tray to show "Docker Desktop is running"

## Step 2: Run Apache Atlas with Docker

### Option A: Quick Start (Single Container)
Run the following command in PowerShell:
```powershell
docker run -d `
  --name atlas `
  -p 21000:21000 `
  -e JAVA_OPTS="-Xms2g -Xmx2g" `
  apache/atlas:latest
```

### Option B: Docker Compose (Recommended - Full Stack)
1. Create a `docker-compose.yml` file in your project directory
2. Use the configuration below for a complete Atlas setup with dependencies

### Wait for Atlas to Start
Atlas takes 5-10 minutes to fully initialize. Monitor progress:
```powershell
docker logs -f atlas
```

Look for the message: "Apache Atlas Server started"

### Access Atlas UI
Once started, open your browser and navigate to:
- URL: http://localhost:21000
- Default Username: `admin`
- Default Password: `admin`

## Step 3: Docker Compose Configuration (Full Setup)

Create a `docker-compose.yml` file with the following content:

```yaml
version: '3.8'

services:
  atlas:
    image: apache/atlas:latest
    container_name: apache-atlas
    ports:
      - "21000:21000"
    environment:
      - JAVA_OPTS=-Xms2g -Xmx2g
    volumes:
      - atlas-data:/opt/apache-atlas/data
      - atlas-logs:/opt/apache-atlas/logs
    restart: unless-stopped

volumes:
  atlas-data:
  atlas-logs:
```

To start with docker-compose:
```powershell
docker-compose up -d
```

To stop:
```powershell
docker-compose down
```

## Common Commands

### Check Container Status
```powershell
docker ps
```

### View Logs
```powershell
docker logs atlas
docker logs -f atlas  # Follow logs in real-time
```

### Stop Atlas
```powershell
docker stop atlas
```

### Start Atlas
```powershell
docker start atlas
```

### Remove Container
```powershell
docker stop atlas
docker rm atlas
```

### Remove All Data (Clean Restart)
```powershell
docker stop atlas
docker rm atlas
docker volume prune  # Remove unused volumes
```

## Troubleshooting

### Docker Desktop Won't Start
- Ensure virtualization is enabled in BIOS
- Check if Hyper-V or WSL 2 is properly installed
- Restart Docker Desktop service

### Atlas Takes Too Long to Start
- Increase memory allocation in Docker Desktop settings (4GB minimum)
- Check logs for errors: `docker logs atlas`

### Port Already in Use
If port 21000 is already in use:
```powershell
docker run -d --name atlas -p 22000:21000 apache/atlas:latest
```
Then access at http://localhost:22000

### Container Exits Immediately
- Check logs: `docker logs atlas`
- Ensure sufficient memory is allocated
- Try pulling the latest image: `docker pull apache/atlas:latest`

## Next Steps

1. **Explore Atlas UI**: Navigate to http://localhost:21000 after installation
2. **Create Entities**: Define your data assets and metadata
3. **Set Up Classifications**: Create tags for data governance
4. **Configure Lineage**: Track data flow across systems
5. **Integration**: Connect Atlas with your data sources (Hive, Kafka, etc.)

## Additional Resources

- [Apache Atlas Documentation](https://atlas.apache.org/)
- [Docker Desktop Documentation](https://docs.docker.com/desktop/windows/)
- [Atlas REST API Reference](https://atlas.apache.org/api/v2/)

## Production Considerations

For production environments, consider:
- Using external databases (PostgreSQL instead of embedded HBase)
- Setting up Kafka cluster for notifications
- Configuring authentication (LDAP/AD)
- Enabling SSL/TLS
- Backing up Atlas metadata regularly
- Horizontal scaling with multiple Atlas instances

---

**Note**: This guide uses Docker for ease of setup. For production deployments, consider native installation with proper infrastructure planning.
