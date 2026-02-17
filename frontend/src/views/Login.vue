<template>
  <div class="login-container">
    <div class="login-card">
      <h1>BrightSteps</h1>
      <h2>Welcome Back!</h2>
      
      <div v-if="error" class="error">{{ error }}</div>
      
      <form @submit.prevent="handleLogin">
        <div class="input-group">
          <label>Username</label>
          <input 
            type="text" 
            v-model="username" 
            required 
            placeholder="Enter your username"
          />
        </div>
        
        <div class="input-group">
          <label>Password</label>
          <input 
            type="password" 
            v-model="password" 
            required 
            placeholder="Enter your password"
          />
        </div>
        
        <button type="submit" class="btn btn-primary" :disabled="loading">
          {{ loading ? 'Logging in...' : 'Login' }}
        </button>
      </form>
      
      <p class="register-link">
        Don't have an account? 
        <router-link to="/register">Register here</router-link>
      </p>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth'

export default {
  name: 'Login',
  setup() {
    const router = useRouter()
    const authStore = useAuthStore()
    
    const username = ref('')
    const password = ref('')
    const error = ref('')
    const loading = ref(false)
    
    const handleLogin = async () => {
      error.value = ''
      loading.value = true
      
      const result = await authStore.login(username.value, password.value)
      
      if (result.success) {
        await authStore.fetchCurrentUser()
        router.push('/dashboard')
      } else {
        error.value = result.error
      }
      
      loading.value = false
    }
    
    return {
      username,
      password,
      error,
      loading,
      handleLogin
    }
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 20px;
}

.login-card {
  background: white;
  border-radius: 16px;
  padding: 40px;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
}

.login-card h1 {
  color: #667eea;
  font-size: 32px;
  margin-bottom: 8px;
  text-align: center;
}

.login-card h2 {
  color: #333;
  font-size: 24px;
  margin-bottom: 32px;
  text-align: center;
  font-weight: 400;
}

.register-link {
  text-align: center;
  margin-top: 24px;
  color: #666;
}

.register-link a {
  color: #667eea;
  text-decoration: none;
  font-weight: 600;
}

.register-link a:hover {
  text-decoration: underline;
}
</style>


