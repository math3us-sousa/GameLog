import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: 'home',
    loadComponent: () => import('./home/home.page').then((m) => m.HomePage),
  },
  {
    path: '',
    redirectTo: 'login',
    pathMatch: 'full',
  },
  {
    path: 'login',
    loadComponent: () => import('./pages/login/login.page').then( m => m.LoginPage)
  },
  {
    path: 'jogo-form',
    loadComponent: () => import('./pages/jogo-form/jogo-form.page').then( m => m.JogoFormPage)
  },
  {
    //Mesma página, mas recebendo o ID do jogo
    path: 'jogo-form/:id',
    loadComponent: () => import('./pages/jogo-form/jogo-form.page').then( m => m.JogoFormPage)
  },
  {
    path: 'registro',
    loadComponent: () => import('./pages/registro/registro.page').then( m => m.RegistroPage)
  },
];
