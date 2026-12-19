<script setup lang="ts">
import { user } from '../auth';
import { ref, onMounted } from 'vue';

const isDark = ref(false)

function applyTheme(theme: string) {
  document.documentElement.setAttribute('data-theme', theme)
  localStorage.setItem('theme', theme)
  isDark.value = theme == 'dark'
}

function toggleTheme() {
  applyTheme(isDark.value ? 'bumblebee' : 'dark')
}

function closeDropdown(event: Event) {
  (event.currentTarget as  HTMLElement)?.blur();
}

onMounted(() => {
  const saved = localStorage.getItem('theme')
  if (saved) applyTheme(saved)
    })


</script>

<template>
    <header class="bg-base-100 text-base-context">
       <label for="app-drawer" aria-label="toggle sidebar" class="btn btn-square btn-ghost drawer-button">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke-linejoin="round" stroke-linecap="round" stroke-width="2" fill="none" stroke="currentColor" class="my-1.5 inline-block size-4"><path d="M4 4m0 2a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2z"></path><path d="M9 4v16"></path><path d="M14 10l2 2l-2 2"></path></svg>
        </label>

        <div class="ml-auto flex items-center gap-2">

            <button class="btn btn-ghost btn-circle" @click="toggleTheme" :aria-label="isDark ? 'Switch to light mode' : 'Switch to dark mode'">
              <svg v-if="isDark" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke-linejoin="round" stroke-linecap="round" stroke-width="2" fill="none" stroke="currentColor" class="size-5">
                <circle cx="12" cy="12" r="4"></circle>
                <path d="M3 12h1m8 -9v1m8 8h1m-9 8v1m-6.4 -15.4l.7 .7m12.1 -.7l-.7 .7m0 11.4l.7 .7m-12.1 -.7l-.7 .7"></path>
              </svg>
              <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke-linejoin="round" stroke-linecap="round" stroke-width="2" fill="none" stroke="currentColor" class="size-5">
                <path d="M12 3c.132 0 .263 0 .393 0a7.5 7.5 0 0 0 7.92 12.446a9 9 0 1 1 -8.313 -12.454z"></path>
              </svg>
            </button>

            <div v-if="user" class="dropdown dropdown-end">
                <div tabindex="0" role="button" class="btn btn-ghost btn-circle avatar avatar-placeholder">
                    <div class="bg-neutral text-neutral-content w-10 rounded-full">
                        <span>{{ user.username[0].toUpperCase() }}</span>
                    </div>
                </div>
                <ul tabindex="0" class="menu menu-sm dropdown-content z-50 mt-3 p-2 shadow bg-base-100 rounded-box w-52 text-left">
                    <li class="menu-title">{{ user.username }}</li>
                    <li><router-link to="/profile" @click="closeDropdown">Profile</router-link></li>
                    <li><router-link to="/logout" @click="closeDropdown">Logout</router-link></li>
                </ul>
            </div>
        </div>
    </header>
</template>

<style scoped>

header {
  position: sticky;
  top: 0;
  z-index: 20;
  width: 100%;
  padding: 10px 0;
  display: flex;
  text-align: center;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  padding: 10px 16px;
}

</style>
