import { defineStore } from 'pinia'
import { useAuthStore } from './auth'

export const useTaskStore = defineStore('tasks', {
    state: () => ({
        tasks: [] as any[],
        loading: false
    }),

    actions: {
        async fetchTasks() {
            this.loading = true
            const config = useRuntimeConfig()
            const authStore = useAuthStore()
            try {
                this.tasks = await $fetch(`${config.public.apiBase}/tasks`, {
                    headers: authStore.token ? {
                        'Authorization': `Bearer ${authStore.token}`
                    } : {}
                })
            } catch (e) {
                console.error(e)
            } finally {
                this.loading = false
            }
        },

        async createTask(payload: any) {
            const config = useRuntimeConfig()
            const authStore = useAuthStore()
            await $fetch(`${config.public.apiBase}/tasks`, {
                method: 'POST',
                body: payload,
                headers: authStore.token ? {
                    'Authorization': `Bearer ${authStore.token}`
                } : {}
            })
            await this.fetchTasks()
        },

        async updateTask(id: string, payload: any) {
            const config = useRuntimeConfig()
            const authStore = useAuthStore()
            await $fetch(`${config.public.apiBase}/tasks/${id}`, {
                method: 'PUT',
                body: payload,
                headers: authStore.token ? {
                    'Authorization': `Bearer ${authStore.token}`
                } : {}
            })
            await this.fetchTasks()
        },

        async deleteTask(id: string) {
            const config = useRuntimeConfig()
            const authStore = useAuthStore()
            await $fetch(`${config.public.apiBase}/tasks/${id}`, {
                method: 'DELETE',
                headers: authStore.token ? {
                    'Authorization': `Bearer ${authStore.token}`
                } : {}
            })
            await this.fetchTasks()
        }
    }
})
