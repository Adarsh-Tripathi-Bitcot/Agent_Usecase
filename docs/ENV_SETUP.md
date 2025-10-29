# Environment Setup Guide

## Creating the .env File

The `.env` file is required for the application to run. It contains sensitive information and configuration settings.

### Step 1: Create the .env file

Create a new file named `.env` in the project root directory:

```bash
touch .env
```

Or manually create the file using your preferred text editor.

### Step 2: Add Required Variables

Add the following content to your `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key_here
LOG_LEVEL=INFO
LOG_FORMAT=colored
ENVIRONMENT=development
```

### Step 3: Replace with Actual Values

#### OPENAI_API_KEY

1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)
5. Replace `your_openai_api_key_here` with your actual key

**Important**: Never commit your `.env` file to version control!

#### LOG_LEVEL (Optional)

Options:
- `DEBUG`: Very verbose logging
- `INFO`: Standard logging (default)
- `WARNING`: Only warnings and errors
- `ERROR`: Only errors

#### LOG_FORMAT (Optional)

Options:
- `colored`: Colored console output (default, for development)
- `json`: Structured JSON logs (for production)

#### ENVIRONMENT (Optional)

Options:
- `development`: Development mode with debug enabled
- `production`: Production mode

### Example .env File

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-proj-abc123xyz...

# Logging Configuration
LOG_LEVEL=INFO
LOG_FORMAT=colored

# Environment
ENVIRONMENT=development
```

## Security Best Practices

1. **Never commit .env to version control**
   - The `.gitignore` file already excludes `.env`
   - Double-check that your `.env` is not tracked by git

2. **Keep your API keys secure**
   - Never share your API keys
   - Rotate keys regularly
   - Use different keys for development and production

3. **Environment-specific configuration**
   - Use different API keys for dev/staging/prod
   - Use production-specific settings in production

## Verifying Your Setup

After creating the `.env` file, verify it's working:

```bash
# Test configuration loading
python -c "from config.config import settings; print(f'API Key loaded: {settings.openai_api_key[:10]}...')"
```

If you see an error, check:
1. The `.env` file exists in the project root
2. No syntax errors in the `.env` file
3. The file is not empty

## Troubleshooting

### Issue: FileNotFoundError: .env

**Problem**: The `.env` file doesn't exist

**Solution**: Create the `.env` file as described above

### Issue: KeyError or missing environment variables

**Problem**: Missing required variables in `.env`

**Solution**: Ensure all required variables are present:
- `OPENAI_API_KEY` is mandatory

### Issue: Invalid API key error

**Problem**: The API key format is incorrect

**Solution**: 
1. Ensure the key starts with `sk-`
2. Check for extra spaces or quotes
3. Get a new key from OpenAI if needed

### Issue: Rate limit errors

**Problem**: API usage limits exceeded

**Solution**:
1. Check your OpenAI account billing
2. Add credits to your account
3. Wait for rate limits to reset

## Production Environment

For production deployment:

1. Set `ENVIRONMENT=production`
2. Set `LOG_FORMAT=json` for structured logging
3. Use environment variables from your hosting platform
4. Never hardcode secrets in the codebase
5. Use secrets management tools (AWS Secrets Manager, HashiCorp Vault, etc.)

## Testing Without OpenAI API Key

For testing purposes, you can create a mock/fallback mode. However, the full agent functionality requires a valid OpenAI API key.


