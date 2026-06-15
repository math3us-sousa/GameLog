import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';
import { 
  IonHeader, IonToolbar, IonTitle, IonContent, IonItem, IonLabel, 
  IonInput, IonSelect, IonSelectOption, IonButton, IonBackButton, 
  IonButtons, ToastController, NavController 
} from '@ionic/angular/standalone';
import { JogoService } from '../../services/jogo';

@Component({
  selector: 'app-jogo-form',
  templateUrl: './jogo-form.page.html',
  styleUrls: ['./jogo-form.page.scss'],
  standalone: true,
  imports: [
    IonHeader, IonToolbar, IonTitle, IonContent, IonItem, IonLabel, 
    IonInput, IonSelect, IonSelectOption, IonButton, IonBackButton, 
    IonButtons, CommonModule, FormsModule
  ]
})
export class JogoFormPage implements OnInit {
  jogoId: number | null = null;
  jogo: any = { titulo: '', plataforma: '', status: 'NA_FILA', nota: null, tempo_jogado: 0 };

  constructor(
    private jogoService: JogoService, 
    private navCtrl: NavController, // NavController garante transições mais fluidas no Ionic
    private route: ActivatedRoute,
    private toastController: ToastController // Controle das mensagens flutuantes
  ) {}

  ngOnInit() {
    const id = this.route.snapshot.paramMap.get('id');
    if (id) {
      this.jogoId = +id;
      this.jogoService.getJogo(this.jogoId).subscribe({
        next: (dados) => {
          // Limpamos o campo de imagem para o Django não rejeitar o arquivo na edição
          const dadosLimpos = { ...dados };
          delete dadosLimpos.imagem; 
          this.jogo = dadosLimpos;
        },
        error: (err) => this.mostrarToast('Erro ao carregar jogo da API.', 'danger')
      });
    }
  }

  salvar() {
    if (this.jogoId) {
      this.jogoService.updateJogo(this.jogoId, this.jogo).subscribe({
        next: () => {
          this.mostrarToast('Jogo editado com sucesso!', 'success');
          this.navCtrl.navigateBack('/home'); // Força a volta para a lista
        },
        error: (err) => {
          console.error(err);
          this.mostrarToast('Erro ao editar jogo. Tente novamente.', 'danger');
        }
      });
    } else {
      this.jogoService.createJogo(this.jogo).subscribe({
        next: () => {
          this.mostrarToast('Jogo salvo com sucesso!', 'success');
          this.navCtrl.navigateBack('/home'); // Força a volta para a lista
        },
        error: (err) => {
          console.error(err);
          this.mostrarToast('Erro ao salvar jogo. Tente novamente.', 'danger');
        }
      });
    }
  }

  // Função para criar o balão de mensagem rápida
  async mostrarToast(mensagem: string, cor: string) {
    const toast = await this.toastController.create({
      message: mensagem,
      duration: 2500,
      color: cor,
      position: 'top'
    });
    toast.present();
  }
}
