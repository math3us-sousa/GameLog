import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
// 1. Adicionamos o IonText na linha abaixo
import { IonContent, IonHeader, IonTitle, IonToolbar, IonItem, IonLabel, IonInput, IonButton, IonText } from '@ionic/angular/standalone';
import { AuthService } from '../../services/auth';
import { Router } from '@angular/router';

@Component({
  selector: 'app-login',
  templateUrl: './login.page.html',
  styleUrls: ['./login.page.scss'],
  standalone: true,
  // 2. Adicionamos o IonText dentro deste array de imports também:
  imports: [IonContent, IonHeader, IonTitle, IonToolbar, IonItem, IonLabel, IonInput, IonButton, IonText, CommonModule, FormsModule]
})
export class LoginPage {
  usuario = '';
  senha = '';
  erro = false;

  constructor(private authService: AuthService, private router: Router) {}

  fazerLogin() {
    this.authService.login(this.usuario, this.senha).subscribe({
      next: (res) => {
        this.router.navigate(['/home']); 
      },
      error: (err) => {
        console.error('Erro de login', err);
        this.erro = true;
      }
    });
  }
}
