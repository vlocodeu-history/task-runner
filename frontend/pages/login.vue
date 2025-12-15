<script setup lang="ts">
const email = ref('')
const password = ref('')
const error = ref('')
const router = useRouter()
const { $api } = useNuxtApp() // Assuming we might make a plugin or just use Fetch
// Better: use the store action

import { useAuthStore } from '~/stores/auth'
const authStore = useAuthStore()

const login = async () => {
  try {
    await authStore.login(email.value, password.value)
    router.push('/')
  } catch (e: any) {
    error.value = e.data?.detail || 'Login failed'
  }
}
</script>

<template>
  <div class="flex justify-center items-center h-[80vh]">
    <div class="w-full max-w-md bg-white dark:bg-gray-800 rounded-2xl shadow-xl border border-gray-100 dark:border-gray-700 p-10 transform transition-all hover:scale-[1.01]">
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-indigo-600 mb-2">Welcome Back</h1>
        <p class="text-gray-500 dark:text-gray-400">Sign in to continue managing your tasks</p>
      </div>

      <form @submit.prevent="login" class="space-y-6">
        <div>
          <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">Email Address</label>
          <input 
            v-model="email" 
            type="email" 
            class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-900 focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" 
            placeholder="you@example.com"
            required 
          />
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">Password</label>
          <input 
            v-model="password" 
            type="password" 
            class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-900 focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" 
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
          class="w-full py-3.5 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 text-white font-bold shadow-lg hover:shadow-blue-500/30 active:scale-[0.98] transition-all"
        >
          Sign In
        </button>
      </form>
      
      <div class="mt-8 text-center text-sm text-gray-500">
        Don't have an account? 
        <NuxtLink to="/register" class="font-semibold text-blue-600 hover:text-indigo-600 transition-colors">Create account</NuxtLink>
      </div>
    </div>
  </div>
</template>
