<script setup lang="ts">
import { useAuthStore } from '~/stores/auth'

const email = ref('')
const password = ref('')
const error = ref('')
const router = useRouter()
const authStore = useAuthStore()

const register = async () => {
  if (password.value.length > 72) {
    error.value = 'Password must be 72 characters or less'
    return
  }
  try {
    await authStore.register(email.value, password.value)
    router.push('/login')
  } catch (e: any) {
    error.value = e.data?.detail || 'Registration failed'
  }
}
</script>

<template>
  <div class="flex justify-center items-center h-[80vh]">
    <div class="w-full max-w-md bg-white dark:bg-gray-800 rounded-2xl shadow-xl border border-gray-100 dark:border-gray-700 p-10 transform transition-all hover:scale-[1.01]">
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-emerald-600 to-teal-600 mb-2">Create Account</h1>
        <p class="text-gray-500 dark:text-gray-400">Join thousands of task runners today</p>
      </div>

      <form @submit.prevent="register" class="space-y-6">
        <div>
          <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">Email Address</label>
          <input 
            v-model="email" 
            type="email" 
            class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-900 focus:ring-2 focus:ring-emerald-500 focus:border-transparent outline-none transition-all" 
            placeholder="you@example.com"
            required 
          />
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">Password</label>
          <input 
            v-model="password" 
            type="password" 
            class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-900 focus:ring-2 focus:ring-emerald-500 focus:border-transparent outline-none transition-all" 
            placeholder="••••••••"
            required 
          />
        </div>
        
        <div v-if="error" class="p-3 rounded-lg bg-red-50 text-red-600 text-sm flex items-center">
            <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            {{ error }}
        </div>

        <button 
          type="submit" 
          class="w-full py-3.5 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-600 text-white font-bold shadow-lg hover:shadow-emerald-500/30 active:scale-[0.98] transition-all"
        >
          Sign Up
        </button>
      </form>
      
      <div class="mt-8 text-center text-sm text-gray-500">
        Already have an account? 
        <NuxtLink to="/login" class="font-semibold text-blue-600 hover:text-indigo-600 transition-colors">Login here</NuxtLink>
      </div>
    </div>
  </div>
</template>
