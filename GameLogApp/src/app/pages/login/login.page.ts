import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router'; 
import { IonContent, IonHeader, IonTitle, IonToolbar, IonItem, IonLabel, IonInput, IonButton, IonText } from '@ionic/angular/standalone';
import { AuthService } from '../../services/auth';

@Component({
  selector: 'app-login',
  templateUrl: './login.page.html',
  styleUrls: ['./login.page.scss'],
  standalone: true,
  imports: [IonContent, IonHeader, IonTitle, IonToolbar, IonItem, IonLabel, IonInput, IonButton, IonText, CommonModule, FormsModule, RouterModule]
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
