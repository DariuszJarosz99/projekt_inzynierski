import { createRouter, createWebHistory } from 'vue-router'
import OpenPackView from './views/OpenPackView.vue'

// Historia, statystyki i logowanie dostaną swoje trasy, gdy powstaną ich widoki.
const routes = [{ path: '/', name: 'open-pack', component: OpenPackView }]

export default createRouter({
  history: createWebHistory(),
  routes,
})
