// src/app/pages/login/login.page.ts
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { IonContent, IonHeader, IonTitle, IonToolbar, IonItem, IonLabel, IonInput, IonButton, IonToast } from '@ionic/angular/standalone';
import { AuthService } from '../../services/auth';
import { Router } from '@angular/router';

@Component({
  selector: 'app-login',
  templateUrl: './login.page.html',
  styleUrls: ['./login.page.scss'],
  standalone: true,
  imports: [IonContent, IonHeader, IonTitle, IonToolbar, IonItem, IonLabel, IonInput, IonButton, CommonModule, FormsModule]
})
export class LoginPage {
  usuario = '';
  senha = '';
  erro = false;

  constructor(private authService: AuthService, private router: Router) {}

  fazerLogin() {
    this.authService.login(this.usuario, this.senha).subscribe({
      next: (res) => {
        // Login com sucesso! O token já foi salvo pelo AuthService.
        // Vamos redirecionar para a home do app (criaremos no próximo passo)
        this.router.navigate(['/home']); 
      },
      error: (err) => {
        // Se errar a senha, o Django retorna erro (geralmente 400 Bad Request)
        console.error('Erro de login', err);
        this.erro = true;
      }
    });
  }
}
